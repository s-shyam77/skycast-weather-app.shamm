import streamlit as st
import requests
from datetime import datetime

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="SkyCast Weather",
    page_icon="🌦️",
    layout="centered"
)

# ---------------- CSS ----------------
st.markdown("""
<style>
/* 1. App ka Badal/Sky Background */
.stApp {
    background: linear-gradient(-45deg, #a1c4fd, #c2e9fb, #e0c3fc, #8ec5fc);
    background-size: 400% 400%;
    animation: gradientSky 15s ease infinite;
}

@keyframes gradientSky {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

/* 2. Headings, Text aur Metrics ka Styling */
h1, h2, h3, h4, h5, h6 {
    color: #1e3c72;
    text-align: center;
    font-weight: 600;
}

p {
    color: #334155;
    text-align: center;
}

[data-testid="stMetricValue"] {
    color: #0f172a;
    font-size: 32px;
    font-weight: bold;
}

[data-testid="stMetricLabel"] {
    color: #334155;
    font-size: 16px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("🌦 SkyCast")

st.sidebar.success("Python Weather Forecast Project")

st.sidebar.markdown("---")

st.sidebar.info("""
Search any city to get:

🌡 Temperature

💧 Humidity

💨 Wind Speed

🌅 Sunrise

🌇 Sunset
""")

# ---------------- TITLE ----------------

st.title("🌦 SkyCast Weather Forecast")

st.markdown(
    "<h4 style='text-align:center;'>Get Real-Time Weather Information</h4>",
    unsafe_allow_html=True
)

today = datetime.now().strftime("%d %B %Y | %I:%M %p")
st.markdown(f"<p style='text-align:center;'>{today}</p>", unsafe_allow_html=True)

st.markdown("---")

# ---------------- INPUT ----------------

city = st.text_input("🏙 Enter City Name")

# ---------------- BUTTON ----------------

if st.button("🔍 Get Weather"):

    if city.strip() == "":
        st.warning("Please Enter City Name")

    else:

        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"

        geo = requests.get(geo_url).json()

        if "results" not in geo:

            st.error("City Not Found")

        else:

            result = geo["results"][0]

            lat = result["latitude"]
            lon = result["longitude"]
            country = result.get("country", "N/A")

            weather_url = (
                f"https://api.open-meteo.com/v1/forecast?"
                f"latitude={lat}&longitude={lon}"
                f"&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
                f"&daily=sunrise,sunset"
                f"&timezone=auto"
            )

            weather = requests.get(weather_url).json()

            current = weather["current"]
            daily = weather["daily"]

            st.success(f"Weather Report for {city.title()}")

            col1, col2 = st.columns(2)

            with col1:

                st.metric("🌡 Temperature", f"{current['temperature_2m']} °C")

                st.metric("💧 Humidity", f"{current['relative_humidity_2m']} %")

                st.progress(current["relative_humidity_2m"]/100)

                st.metric("🌍 Country", country)

            with col2:

                st.metric("💨 Wind Speed", f"{current['wind_speed_10m']} km/h")

                st.metric("🌅 Sunrise", daily["sunrise"][0][11:16])

                st.metric("🌇 Sunset", daily["sunset"][0][11:16])

            st.markdown("---")

            col3, col4 = st.columns(2)

            with col3:
                st.metric("📍 Latitude", lat)

            with col4:  
                st.metric("📍 Longitude", lon)