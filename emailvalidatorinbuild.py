import streamlit as st
from email_validator import validate_email,EmailNotValidError

st.title("Email Validator")
email=st.text_input("Enter Your Email Id")

if st.button("Validate"):
    try:
        valid=validate_email(email)
        st.success(f"✓ valid email:{valid.email}")
    except EmailNotValidErros as e:
        st.error("❌ invalid email:{e}")