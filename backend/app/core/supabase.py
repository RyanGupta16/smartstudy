"""
Supabase client configuration and utilities
"""

from supabase import create_client, Client
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)


def get_supabase_client() -> Client:
    """
    Get Supabase client instance
    Uses service role key for backend operations
    """
    try:
        supabase: Client = create_client(
            settings.SUPABASE_URL,
            settings.SUPABASE_SERVICE_KEY
        )
        return supabase
    except Exception as e:
        logger.error(f"Failed to create Supabase client: {str(e)}")
        # Return None if Supabase is not configured
        logger.warning("Supabase client initialization failed - some features will be disabled")
        return None


# Global Supabase client
try:
    supabase_client = get_supabase_client()
except:
    supabase_client = None
    logger.warning("Running without Supabase connection")
