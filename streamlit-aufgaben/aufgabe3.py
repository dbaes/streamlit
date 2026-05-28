import streamlit as st
import pandas as pd

# Titel der App
st.title("Temperatur-Übersicht")

# Cache für die CSV-Datei (wird nur einmal geladen)
@st.cache_data
def lade_temperaturen():
    return pd.read_csv("daten.csv")

# Daten laden
df = lade_temperaturen()

# --- Layout: 2 Spalten mit Metriken ---
col1, col2 = st.columns(2)
with col1:
    # Durchschnittstemperatur
    durchschnitt = df["Temperatur"].mean()
    st.metric("Durchschnittstemperatur", f"{durchschnitt:.1f} °C")
with col2:
    # Höchste Temperatur
    maximum = df["Temperatur"].max()
    st.metric("Höchste Temperatur", f"{maximum:.1f} °C")

# --- Filter: Datum auswählen ---
st.subheader("Filter nach Datum")
ausgewaehltes_datum = st.selectbox(
    "Wähle ein Datum:",
    options=["Alle"] + df["Datum"].tolist()
)

# Daten filtern
if ausgewaehltes_datum == "Alle":
    gefilterter_df = df
else:
    gefilterter_df = df[df["Datum"] == ausgewaehltes_datum]

# --- Gefilterte Daten anzeigen ---
st.subheader("Gefilterte Daten")
st.dataframe(gefilterter_df, use_container_width=True)

# --- Bonus: Temperaturverlauf als Linie ---
st.subheader("Temperaturverlauf")
st.line_chart(df.set_index("Datum")["Temperatur"])