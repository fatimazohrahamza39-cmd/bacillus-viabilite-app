import streamlit as st
import pandas as pd
import joblib

model = joblib.load("modele_viabilite_bacillus.pkl")

st.title("Prédiction de viabilité — Bacillus subtilis encapsulé")
st.write("Renseigne les paramètres de ta formulation pour estimer la viabilité bactérienne.")
alginate = st.slider("Concentration alginate de sodium (%)", 0.5, 4.0, 3.0)
cacl2 = st.slider("Concentration CaCl2 (%)", 0.5, 4.0, 2.5)
bead_diameter = st.slider("Diamètre des billes (mm)", 0.5, 4.0, 2.0)
ph = st.slider("pH de la solution", 5.0, 8.5, 7.0)
n0 = st.slider("Concentration bactérienne initiale (log UFC/g)", 6.0, 10.0, 9.0)
gelation_time = st.slider("Temps de gélification (min)", 15, 120, 60)
temperature = st.slider("Température de stockage (°C)", 4, 37, 4)
humidity = st.slider("Humidité relative (%)", 20, 90, 40)
additive_conc = st.slider("Concentration additif protecteur (%)", 0.0, 10.0, 5.0)
storage_time = st.slider("Durée de stockage (jours)", 0, 90, 30)

gelation_method = st.selectbox("Méthode de gélification", ["Externe (extrusion)", "Interne (émulsion)"])
drying_method = st.selectbox("Méthode de séchage", ["Lyophilisation", "Séchage_air_ambiant", "Séchage_étuve_40C", "Aucun_(billes_humides)"])
additive = st.selectbox("Additif protecteur", ["Aucun", "Tréhalose", "Glycérol", "Amidon", "Lait_écrémé"])
packaging = st.selectbox("Type d'emballage", ["Sachet_aluminium_scellé", "Flacon_plastique", "Sachet_papier", "Vrac_non_emballé"])
if st.button("Prédire la viabilité"):
    nouvel_echantillon = pd.DataFrame([{
        "storage_time_days": storage_time,
        "alginate_concentration_pct": alginate,
        "cacl2_concentration_pct": cacl2,
        "bead_diameter_mm": bead_diameter,
        "initial_bacterial_conc_log_cfu_g": n0,
        "alginate_solution_pH": ph,
        "gelation_time_min": gelation_time,
        "storage_temperature_C": temperature,
        "storage_relative_humidity_pct": humidity,
        "additive_concentration_pct": additive_conc,
        "gelation_method": gelation_method,
        "drying_method": drying_method,
        "protective_additive": additive,
        "packaging_type": packaging,
    }])

    prediction = model.predict(nouvel_echantillon)[0]

    st.subheader("Résultat de la prédiction")
    st.write(f"Viabilité estimée après {storage_time} jours : **{prediction:.2f} log UFC/g**")
    st.write(f"Soit environ **{10**prediction:,.0f} UFC/g**")
