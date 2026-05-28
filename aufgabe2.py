import streamlit as st

st.title("Zähler-App mit Session State")

# --- falsch ---
# counter = 0
# if st.button("Klick mich (falsch)"):
#     counter += 1
# st.write(f"Zähler (falsch): {counter}")
# → Problem: Die Variable wird bei jedem Rerun zurückgesetzt!

# --- richtig  ---
if "counter" not in st.session_state:
    st.session_state.counter = 0  # Initialisierung

if st.button("Klick mich (korrekt)"):
    st.session_state.counter += 1

st.write(f"Zähler (korrekt): {st.session_state.counter}")

# Reset-Button
if st.button("Reset"):
    st.session_state.counter = 0