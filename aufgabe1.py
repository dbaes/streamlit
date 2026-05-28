import streamlit as st

# App-Titel
st.title("Meine erste Streamlit-App – [Doris Bäs-Fischlmair]")

# Widgets: Text-Eingabe und Slider
name = st.text_input("Wie heißt du?")
alter = st.slider("Wie alt bist du?", 0, 100, 25)

# Bedingte Ausgabe (Rerun-Prinzip: App wird bei jeder Interaktion neu ausgeführt)
if name:
    st.write(f"Hallo, {name}! Du bist {alter} Jahre alt.")
else:
    st.write("Bitte gib deinen Namen ein.")

# Kommentar zum Rerun-Prinzip
# Streamlit führt das Skript bei jeder Aktion neu aus.
# Deshalb wird der Code von oben nach unten durchlaufen, als wäre es ein neues Programm.