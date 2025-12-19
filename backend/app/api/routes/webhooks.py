"""
Stripe Webhooks API Routes
Handles subscription events from Stripe
"""

from fastapi import APIRouter, Request, HTTPException, Header
import stripe
import logging
from app.core.config import settings
from app.core.supabase import supabase_client

logger = logging.getLogger(__name__)

router = APIRouter()

stripe.api_key = settings.STRIPE_SECRET_KEY


@router.post("/stripe")
async def stripe_webhook(request: Request, stripe_signature: str = Header(None)):
    """
    Handle Stripe webhook events
    
    Events handled:
    - customer.subscription.created
    - customer.subscription.updated
    - customer.subscription.deleted
    - invoice.payment_succeeded
    - invoice.payment_failed
    """
    try:
        payload = await request.body()
        
        # Verify webhook signature
        try:
            event = stripe.Webhook.construct_event(
                payload,
                stripe_signature,
                settings.STRIPE_WEBHOOK_SECRET
            )
        except ValueError:
            raise HTTPException(status_code=400, detail="Invalid payload")
        except stripe.error.SignatureVerificationError:
            raise HTTPException(status_code=400, detail="Invalid signature")
        
        # Handle the event
        event_type = event["type"]
        data = event["data"]["object"]
        
        logger.info(f"Received Stripe webhook: {event_type}")
        
        if event_type == "customer.subscription.created":
            await handle_subscription_created(data)
        
        elif event_type == "customer.subscription.updated":
            await handle_subscription_updated(data)
        
        elif event_type == "customer.subscription.deleted":
            await handle_subscription_deleted(data)
        
        elif event_type == "invoice.payment_succeeded":
            await handle_payment_succeeded(data)
        
        elif event_type == "invoice.payment_failed":
            await handle_payment_failed(data)
        
        return {"success": True, "event_type": event_type}
        
    except Exception as e:
        logger.error(f"Webhook error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


async def handle_subscription_created(subscription_data):
    """Handle new subscription creation"""
    customer_id = subscription_data["customer"]
    subscription_id = subscription_data["id"]
    status = subscription_data["status"]
    price_id = subscription_data["items"]["data"][0]["price"]["id"]
    current_period_start = subscription_data["current_period_start"]
    current_period_end = subscription_data["current_period_end"]
    
    # Find user by Stripe customer ID
    user_result = supabase_client.table("profiles").select(
        "id"
    ).eq("stripe_customer_id", customer_id).execute()
    
    if not user_result.data:
        logger.error(f"User not found for Stripe customer {customer_id}")
        return
    
    user_id = user_result.data[0]["id"]
    
    # Create subscription record
    supabase_client.table("subscriptions").insert({
        "user_id": user_id,
        "stripe_subscription_id": subscription_id,
        "stripe_price_id": price_id,
        "status": status,
        "current_period_start": datetime.fromtimestamp(current_period_start).isoformat(),
        "current_period_end": datetime.fromtimestamp(current_period_end).isoformat()
    }).execute()
    
    # Update user profile to Pro
    supabase_client.table("profiles").update({
        "subscription_tier": "pro",
        "subscription_status": status
    }).eq("id", user_id).execute()
    
    logger.info(f"Subscription created for user {user_id}")


async def handle_subscription_updated(subscription_data):
    """Handle subscription updates"""
    subscription_id = subscription_data["id"]
    status = subscription_data["status"]
    current_period_end = subscription_data["current_period_end"]
    cancel_at_period_end = subscription_data["cancel_at_period_end"]
    
    # Update subscription
    result = supabase_client.table("subscriptions").update({
        "status": status,
        "current_period_end": datetime.fromtimestamp(current_period_end).isoformat(),
        "cancel_at_period_end": cancel_at_period_end
    }).eq("stripe_subscription_id", subscription_id).execute()
    
    if result.data:
        user_id = result.data[0]["user_id"]
        
        # Update profile
        supabase_client.table("profiles").update({
            "subscription_status": status
        }).eq("id", user_id).execute()
        
        logger.info(f"Subscription updated: {subscription_id}")


async def handle_subscription_deleted(subscription_data):
    """Handle subscription cancellation"""
    subscription_id = subscription_data["id"]
    
    # Update subscription
    result = supabase_client.table("subscriptions").update({
        "status": "canceled",
        "canceled_at": datetime.utcnow().isoformat()
    }).eq("stripe_subscription_id", subscription_id).execute()
    
    if result.data:
        user_id = result.data[0]["user_id"]
        
        # Downgrade user to free tier
        supabase_client.table("profiles").update({
            "subscription_tier": "free",
            "subscription_status": "canceled"
        }).eq("id", user_id).execute()
        
        logger.info(f"Subscription canceled for user {user_id}")


async def handle_payment_succeeded(invoice_data):
    """Handle successful payment"""
    customer_id = invoice_data["customer"]
    amount = invoice_data["amount_paid"]
    payment_intent_id = invoice_data["payment_intent"]
    
    # Find user
    user_result = supabase_client.table("profiles").select(
        "id"
    ).eq("stripe_customer_id", customer_id).execute()
    
    if user_result.data:
        user_id = user_result.data[0]["id"]
        
        # Record payment
        supabase_client.table("payments").insert({
            "user_id": user_id,
            "stripe_payment_intent_id": payment_intent_id,
            "amount_cents": amount,
            "currency": invoice_data["currency"],
            "status": "succeeded",
            "description": "Subscription payment"
        }).execute()
        
        logger.info(f"Payment succeeded for user {user_id}: ${amount/100}")


async def handle_payment_failed(invoice_data):
    """Handle failed payment"""
    customer_id = invoice_data["customer"]
    
    # Find user
    user_result = supabase_client.table("profiles").select(
        "id"
    ).eq("stripe_customer_id", customer_id).execute()
    
    if user_result.data:
        user_id = user_result.data[0]["id"]
        
        # Update subscription status
        supabase_client.table("profiles").update({
            "subscription_status": "past_due"
        }).eq("id", user_id).execute()
        
        logger.warning(f"Payment failed for user {user_id}")


from datetime import datetime
