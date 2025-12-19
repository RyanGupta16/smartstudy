"""
Core package initialization
"""

from app.core.config import settings
from app.core.supabase import supabase_client
from app.core.prompts import prompt_templates

__all__ = ["settings", "supabase_client", "prompt_templates"]
