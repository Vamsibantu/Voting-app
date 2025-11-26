import streamlit as st
import requests
import os


API_URL = os.getenv("API_URL", "http://localhost:8000")


st.set_page_config(page_title="Voting Registration", layout="centered")


st.title("Voting Registration")


menu = st.sidebar.selectbox("Menu", ["Register", "List Voters"])


if menu == "Register":
    st.header("Register as Voter / Candidate")
    with st.form("register_form"):
        name = st.text_input("Full name")
        age = st.number_input("Age", min_value=0, max_value=150, value=18)
        address = st.text_area("Address")
        adhaar = st.text_input("Aadhaar / Govt ID")
        submitted = st.form_submit_button("Register")


    if submitted:
        payload = {"name": name, "age": int(age), "address": address, "adhaar": adhaar}
        try:
            r = requests.post(f"{API_URL}/register", json=payload, timeout=5)
        except requests.exceptions.RequestException as e:
            st.error(f"Failed to reach backend: {e}")
        else:
            if r.status_code == 200:
                st.success("Registration successful. You are eligible to vote / be a candidate.")
                st.json(r.json())
            else:
# show backend error message
                try:
                    st.error(r.json().get("detail"))
                except Exception:
                    st.error(f"Registration failed (status {r.status_code})")


elif menu == "List Voters":
    st.header("Registered Voters")
    try:
        r = requests.get(f"{API_URL}/voters", timeout=5)
        r.raise_for_status()
        voters = r.json()
    except requests.exceptions.RequestException as e:
        st.error(f"Could not fetch voters: {e}")
        voters = []


    if voters:
        for v in voters:
            st.write(f"**{v['name']}** — Age: {v['age']} — Eligible: {v['eligible']}")
            st.caption(f"Aadhaar: {v['adhaar']} | Address: {v['address']}")
            st.markdown("---")
    else:
        st.info("No voters found.")