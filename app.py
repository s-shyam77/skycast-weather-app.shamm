import streamlit as st
import requests
from datetime import datetime
import streamlit.components.v1 as components

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="SkyCast Weather Pro",
    page_icon="🌦️",
    layout="centered"
)

# ---------------- DYNAMIC COLOR SHIFTING & PREMIUM SQUARE UI ----------------
st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">

<style>
/* Modern Luxury Font Family */
html, body, [class*="css"], .stApp {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
}

/* Multi-Color Dynamic Smooth Transition Background (Dark -> Yellow -> Red -> Green -> Blue) */
.stApp {
    background: linear-gradient(-45deg, 
        #090d16, 
        #1e1b4b, 
        #78350f, /* Soft Muted Amber/Yellow */
        #7f1d1d, /* Warm Muted Red */
        #064e3b, /* Soft Emerald Green */
        #0f172a, 
        #090d16
    );
    background-size: 600% 600%;
    animation: rainbowTheme 28s ease-in-out infinite;
}

@keyframes rainbowTheme {
    0%   { background-position: 0% 50%; }
    20%  { background-position: 25% 100%; }
    40%  { background-position: 50% 50%; }
    60%  { background-position: 75% 0%; }
    80%  { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

/* Headings Styling with Neon Prism Glow */
h1 {
    color: #ffffff !important;
    text-align: center;
    font-weight: 800 !important;
    letter-spacing: -1px;
    text-shadow: 0 0 25px rgba(255, 255, 255, 0.4);
    text-transform: uppercase;
}

h4 {
    color: #e2e8f0 !important;
    text-align: center;
    font-weight: 400 !important;
    letter-spacing: 1px;
    opacity: 0.9;
}

p {
    color: #cbd5e1 !important;
}

/* --- PREMIUM SQUARE INPUT BOX --- */
.stTextInput {
    margin-top: 10px;
    margin-bottom: 25px;
}

.stTextInput > label {
    color: #f1f5f9 !important;
    font-size: 15px !important;
    font-weight: 700 !important;
    letter-spacing: 0.8px;
    text-transform: uppercase;
    margin-bottom: 8px !important;
}

.stTextInput input {
    background: rgba(15, 23, 42, 0.65) !important;
    color: #ffffff !important;
    border: 2px solid rgba(255, 255, 255, 0.25) !important;
    border-radius: 6px !important; /* Premium Crisp Square Edges */
    padding: 16px 20px !important;
    font-size: 17px !important;
    font-weight: 600 !important;
    letter-spacing: 0.5px !important;
    backdrop-filter: blur(20px) !important;
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.4) !important;
    transition: all 0.35s ease-in-out !important;
}

.stTextInput input:focus {
    border-color: #f59e0b !important; /* Glowing Golden Amber Border on Focus */
    box-shadow: 0 0 20px rgba(245, 158, 11, 0.5), inset 0 0 10px rgba(245, 158, 11, 0.2) !important;
    background: rgba(15, 23, 42, 0.85) !important;
}

.stTextInput input::placeholder {
    color: #94a3b8 !important;
    font-weight: 400 !important;
}

/* Glassmorphism Metric Cards */
[data-testid="stMetric"] {
    background: rgba(255, 255, 255, 0.08) !important;
    backdrop-filter: blur(18px) !important;
    -webkit-backdrop-filter: blur(18px) !important;
    border: 1px solid rgba(255, 255, 255, 0.18) !important;
    padding: 20px 24px !important;
    border-radius: 8px !important; /* Square Profile Cards */
    box-shadow: 0 12px 35px rgba(0, 0, 0, 0.35) !important;
    transition: all 0.3s ease !important;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-5px);
    border-color: rgba(255, 255, 255, 0.4) !important;
    box-shadow: 0 15px 40px rgba(0, 0, 0, 0.5) !important;
}

[data-testid="stMetricValue"] {
    color: #ffffff !important;
    font-size: 34px !important;
    font-weight: 800 !important;
    text-shadow: 0 0 15px rgba(255, 255, 255, 0.3);
}

[data-testid="stMetricLabel"] {
    color: #cbd5e1 !important;
    font-size: 13px !important;
    font-weight: 700 !important;
    text-transform: uppercase;
    letter-spacing: 1px;
}

/* Sidebar Styling */
[data-testid="stSidebar"] {
    background: rgba(9, 13, 22, 0.9) !important;
    backdrop-filter: blur(15px);
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("🌦 SkyCast Pro")
st.sidebar.success("Prism Theme Active")
st.sidebar.markdown("---")
st.sidebar.info("""
✨ **Features:**
- 🎨 Spectrum Theme (Yellow, Red, Green & Blue Shift)
- 🔲 Premium Square Typography UI
- 📍 Live Auto GPS Location
- 🏙 Real-Time Search
""")

# ---------------- TITLE ----------------
st.title("🌦 SKYCAST WEATHER")
st.markdown("<h4>Real-Time Meteorological Forecast</h4>", unsafe_allow_html=True)

today = datetime.now().strftime("%A, %d %B %Y | %I:%M %p")
st.markdown(f"<p style='text-align:center; font-size:14px; opacity:0.85; font-weight:600;'>{today}</p>", unsafe_allow_html=True)

st.markdown("---")

# ---------------- BROWSER GEOLOCATION ----------------
loc_html = """
<script>
function getLocation() {
    if (navigator.geolocation) {
        navigator.geolocation.getCurrentPosition(sendPosition, showError);
    }
}
function sendPosition(position) {
    const lat = position.coords.latitude;
    const lon = position.coords.longitude;
    const url = new URL(window.location.href);
    if (!url.searchParams.get("lat")) {
        url.searchParams.set("lat", lat);
        url.searchParams.set("lon", lon);
        window.location.href = url.href;
    }
}
function showError(error) {
    console.log("Location access denied or unavailable.");
}
getLocation();
</script>
"""
components.html(loc_html, height=0, width=0)

# Check Query Params for Live GPS
query_params = st.query_params
user_lat = query_params.get("lat")
user_lon = query_params.get("lon")

# ---------------- PREMIUM INPUT SECTION ----------------
city = st.text_input("🏙 SEARCH CITY", placeholder="Type city name and press Enter...")

lat, lon, location_name = None, None, None

if city.strip() != "":
    # Manual City Search
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
    geo = requests.get(geo_url).json()

    if "results" in geo:
        result = geo["results"][0]
        lat = result["latitude"]
        lon = result["longitude"]
        country = result.get("country", "")
        location_name = f"{result['name']}, {country}"
    else:
        st.error("City Not Found")

elif user_lat and user_lon:
    # Auto GPS Location Fallback
    lat = float(user_lat)
    lon = float(user_lon)
    
    rev_geo_url = f"https://geocoding-api.open-meteo.com/v1/get?latitude={lat}&longitude={lon}"
    try:
        rev_res = requests.get(rev_geo_url).json()
        location_name = rev_res.get("name", "Your Current Location")
    except:
        location_name = "Your Current Location"

# ---------------- WEATHER DATA DISPLAY ----------------
if lat and lon:
    weather_url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={lat}&longitude={lon}"
        f"&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
        f"&daily=sunrise,sunset"
        f"&timezone=auto"
    )

    weather = requests.get(weather_url).json()

    current = weather.get("current", {})
    daily = weather.get("daily", {})

    st.success(f"📍 Location: **{location_name}**")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("🌡 Temperature", f"{current.get('temperature_2m', 'N/A')} °C")
        st.metric("💧 Humidity", f"{current.get('relative_humidity_2m', 'N/A')} %")
        if "relative_humidity_2m" in current:
            st.progress(current["relative_humidity_2m"] / 100)

    with col2:
        st.metric("💨 Wind Speed", f"{current.get('wind_speed_10m', 'N/A')} km/h")
        if "sunrise" in daily and len(daily["sunrise"]) > 0:
            st.metric("🌅 Sunrise", daily["sunrise"][0][11:16])
            st.metric("🌇 Sunset", daily["sunset"][0][11:16])

    st.markdown("---")

    col3, col4 = st.columns(2)
    with col3:
        st.metric("📍 Latitude", f"{lat:.2f}")
    with col4:
        st.metric("📍 Longitude", f"{lon:.2f}")

elif not city:
    st.info("👆 Allow location permissions in your browser or search a city above.")