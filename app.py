"""
InsightForge AI - Supabase Authentication Helper
Production-ready login system.
"""

import os
from supabase import create_client, Client
import streamlit as st
from typing import Optional, Dict

SUPABASE_URL = os.getenv("SUPABASE_URL", "https://your-project.supabase.co")
SUPABASE_KEY = os.getenv("SUPABASE_ANON_KEY", "your-anon-key")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def get_current_user() -> Optional[Dict]:
    """Get current logged in user from session."""
    if "user" in st.session_state:
        return st.session_state.user
    return None

def login_with_email(email: str, password: str) -> bool:
    """Login with email/password."""
    try:
        response = supabase.auth.sign_in_with_password({
            "email": email,
            "password": password
        })
        if response.user:
            st.session_state.user = response.user
            st.session_state.user_id = response.user.id
            return True
        return False
    except Exception as e:
        st.error(f"Login failed: {str(e)}")
        return False

def sign_up(email: str, password: str) -> bool:
    """Create new account."""
    try:
        response = supabase.auth.sign_up({
            "email": email,
            "password": password
        })
        if response.user:
            st.success("Account created! Please check your email to confirm.")
            return True
        return False
    except Exception as e:
        st.error(f"Sign up failed: {str(e)}")
        return False

def logout():
    """Logout current user."""
    if "user" in st.session_state:
        del st.session_state.user
    if "user_id" in st.session_state:
        del st.session_state.user_id
    st.rerun()

def show_login_ui():
    """Display login / signup UI."""
    st.title("🔐 Welcome to InsightForge AI")
    st.markdown("Sign in or create an account to access your personal AI research team.")
    
    tab1, tab2 = st.tabs(["Login", "Sign Up"])
    
    with tab1:
        email = st.text_input("Email", key="login_email")
        password = st.text_input("Password", type="password", key="login_pass")
        if st.button("Login", type="primary"):
            if login_with_email(email, password):
                st.success("Logged in successfully!")
                st.rerun()
    
    with tab2:
        email = st.text_input("Email", key="signup_email")
        password = st.text_input("Password", type="password", key="signup_pass")
        if st.button("Create Account"):
            sign_up(email, password)