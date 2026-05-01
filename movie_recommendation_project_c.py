import streamlit as st
import joblib
import re
import pandas as pd
import numpy as np
import re
import os
import string
from H_M_R_project import run_hollywood_app
from B_M_R_project import run_bollywood_app


# ✅ Page config (sirf yahi file me hona chahiye)
st.set_page_config(layout="wide")



if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

if "active_page" not in st.session_state:
    st.session_state.active_page = None

# ✅ Default page
if "page" not in st.session_state:
    st.session_state.page = "home"


def movie_sidebar():

        st.sidebar.markdown("""
        <style>
        .sidebar-banner {
            padding: 12px 15px;
            border-radius: 10px;

            /* 🔥 Updated lighter gradient */
            background: linear-gradient(135deg, #2c3e50, #4ca1af);

            color: white;
            font-size: 20px;
            font-weight: bold;
            text-align: center;
            margin-bottom: 15px;

            /* ✨ soft glow */
            box-shadow: 0 4px 12px rgba(0,0,0,0.2);
        }

        .sidebar-text {
            color: #e0e0e0;  /* slightly softer white */
            font-size: 14px;
            line-height: 1.6;
        }

        .section-title {
            color: #ffffff;
            font-size: 16px;
            font-weight: bold;
            margin-top: 10px;
        }
        </style>

        <div class="sidebar-banner">
            🎬 Movie Recommender
        </div>
        """, unsafe_allow_html=True)

        # Image
        st.sidebar.image("movie_10.png")

        # Welcome
        st.sidebar.markdown(
            "<div class='section-title'>👋 Welcome</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown(
            "<div class='sidebar-text'>Discover movies you'll love using AI 🚀</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown("---")

        # About Project
        st.sidebar.markdown(
            "<div class='section-title'>🎯 About Project</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown(
            "<div class='sidebar-text'>This system recommends movies based on similarity using Machine Learning & NLP techniques.</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown("---")

        # Features
        st.sidebar.markdown(
            "<div class='section-title'>🚀 Features</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown(
            """
            <div class='sidebar-text'>
            ✔ Smart Movie Recommendations<br>
            ✔ Content-Based Filtering<br>
            ✔ Fast Poster Loading<br>
            ✔ Clean UI Experience<br>
            ✔ AI-Powered Suggestions
            </div>
            """,
            unsafe_allow_html=True
        )
        st.sidebar.markdown("---")

        # Movie Types
        st.sidebar.markdown(
            "<div class='section-title'>🌍 Movie Categories</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown(
            """
            <div class='sidebar-text'>
            🎥 Hollywood Movies (Action, Sci-Fi, Thriller)<br>
            🎬 Bollywood Movies (Drama, Romance, Comedy)<br>
            🌐 Multi-language Recommendations
            </div>
            """,
            unsafe_allow_html=True
        )
        st.sidebar.markdown("---")

        # How to Use
        st.sidebar.markdown(
            "<div class='section-title'>📱 How to Use</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown(
            """
            <div class='sidebar-text'>
            1️⃣ Select a Movie<br>
            2️⃣ Click Recommend<br>
            3️⃣ Get Similar Movies<br>
            4️⃣ Explore Posters
            </div>
            """,
            unsafe_allow_html=True
        )
        st.sidebar.markdown("---")

        # Fun Fact
        st.sidebar.markdown(
            "<div class='section-title'>💡 Did You Know?</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown(
            """
            <div class='sidebar-text'>
            🎬 Thousands of movies are released every year!<br>
            🤖 AI helps you find the best ones instantly.
            </div>
            """,
            unsafe_allow_html=True
        )
        st.sidebar.markdown("---")

        # Developer
        st.sidebar.markdown(
            "<div class='section-title'>🧑‍💻 Developer</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown(
            "<div class='sidebar-text'>Made by: Dev Varshney<br>AI/ML Enthusiast 🚀</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown("---")

        # Contact
        st.sidebar.markdown(
            "<div class='section-title'>📞 Contact</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown(
            """
            <div class='sidebar-text'>
            📱 9058068999<br>
            📧 varshneyd110@gmail.com
            </div>
            """,
            unsafe_allow_html=True
        )
        st.sidebar.markdown("---")

        st.sidebar.image("flag.jpg")

def main_bollywood_sidebar():
        
        
        st.sidebar.markdown("""
    <style>
    .sidebar-banner {
        padding: 12px 15px;
        border-radius: 12px;
        background: linear-gradient(135deg, #ff9a00, #ff3c00);
        color: white;
        font-size: 20px;
        font-weight: bold;
        text-align: center;
        transition: all 0.4s ease;
        cursor: pointer;
        margin-bottom: 20px;
    }

    .sidebar-banner:hover {
        background: linear-gradient(135deg, #ff9a00, #ff3c00);
        color: black;
        transform: scale(1.05);
    }
    </style>

    <div class="sidebar-banner">
        🎬 Bollywood Recommender

    </div>
    """, unsafe_allow_html=True)


        # 🎥 Image
        st.sidebar.image("movie_2.png")

        # 🎯 About Project
        st.sidebar.markdown(
            "<div class='section-title'>🎯 About Project</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown(
            "<div class='sidebar-text'>AI-based Bollywood Movie Recommendation System that suggests similar movies using Machine Learning.</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown("---")


        # 🎬 Bollywood Info
        st.sidebar.markdown(
            "<div class='section-title'>🇮🇳 Bollywood</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown(
            """
            <div class='sidebar-text'>
            🎥 One of the largest film industries in the world<br>
            ❤️ Known for Drama, Romance & Music<br>
            🌟 Famous for iconic stars & storytelling<br>
            🎶 Songs are a major part of movies
            </div>
            """,
            unsafe_allow_html=True
        )
        st.sidebar.markdown("---")


        # 🚀 Features
        st.sidebar.markdown(
            "<div class='section-title'>🚀 Features</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown(
            """
            <div class='sidebar-text'>
            ✔ Personalized Movie Suggestions<br>
            ✔ Content-Based Filtering<br>
            ✔ Fast Poster Display<br>
            ✔ Simple & Clean Interface<br>
            ✔ AI-Powered Recommendations
            </div>
            """,
            unsafe_allow_html=True
        )
        st.sidebar.markdown("---")


        # 📊 Model Info
        st.sidebar.markdown(
            "<div class='section-title'>📊 Model Insights</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown(
            """
            <div class='sidebar-text'>
            🤖 Similarity-Based Recommendation<br>
            📈 High Accuracy Suggestions<br>
            ⚡ Fast Response Time<br>
            🔍 Text Vectorization (TF-IDF)
            </div>
            """,
            unsafe_allow_html=True
        )
        st.sidebar.markdown("---")


        # 💡 Fun Fact
        st.sidebar.markdown(
            "<div class='section-title'>💡 Did You Know?</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown(
            """
            <div class='sidebar-text'>
            🎬 Bollywood produces 1000+ movies every year<br>
            🌍 Huge global fanbase<br>
            🤖 AI helps discover hidden gems instantly
            </div>
            """,
            unsafe_allow_html=True
        )
        st.sidebar.markdown("---")


        # 👨‍💻 About
        st.sidebar.markdown(
            "<div class='section-title'>👨‍💻 About</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown(
            "<div class='sidebar-text'>Select a movie and get similar Bollywood recommendations instantly.</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown("---")


        # 📞 Contact
        st.sidebar.markdown(
            "<div class='section-title'>📞 Contact</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown(
            """
            <div class='sidebar-text'>
            📱 98765XXXXX<br>
            📧 Email Support Available
            </div>
            """,
            unsafe_allow_html=True
        )
        st.sidebar.markdown("---")


        st.sidebar.image("flag.jpg")

def login_bollywood_sidebar():
        
        st.sidebar.markdown("""
        <style>
        .sidebar-banner {
            padding: 12px 15px;
            border-radius: 12px;
            background: linear-gradient(135deg, #ff9a00, #ff3c00);
            color: white;
            font-size: 20px;
            font-weight: bold;
            text-align: center;
            transition: all 0.4s ease;
            cursor: pointer;
            margin-bottom: 20px;
        }

        .sidebar-banner:hover {
            background: linear-gradient(135deg, #ff9a00, #ff3c00);
            color: black;
            transform: scale(1.05);
        }
        </style>

        <div class="sidebar-banner">
            🎬 Bollywood Login Panel

        </div>
        """, unsafe_allow_html=True)


        # 🎥 Image
        st.sidebar.image("movie_5.png")


        # 👋 Welcome
        st.sidebar.markdown(
            "<div class='section-title'>👋 Welcome</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown(
            "<div class='sidebar-text'>Login to explore Bollywood movie recommendations powered by AI.</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown("---")


        # 🎯 About App
        st.sidebar.markdown(
            "<div class='section-title'>🎯 About System</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown(
            "<div class='sidebar-text'>This system suggests similar Bollywood movies based on your selection using Machine Learning techniques.</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown("---")


        # 🇮🇳 Bollywood Info
        st.sidebar.markdown(
            "<div class='section-title'>🇮🇳 About Bollywood</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown(
            """
            <div class='sidebar-text'>
            🎥 One of the largest film industries globally<br>
            ❤️ Famous for Drama, Romance & Emotional Stories<br>
            🎶 Music and Songs are key highlights<br>
            🌟 Known for iconic actors and storytelling
            </div>
            """,
            unsafe_allow_html=True
        )
        st.sidebar.markdown("---")


        # 🚀 Features
        st.sidebar.markdown(
            "<div class='section-title'>🚀 Features</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown(
            """
            <div class='sidebar-text'>
            ✔ Smart Movie Recommendations<br>
            ✔ Content-Based Filtering<br>
            ✔ Fast Poster Loading<br>
            ✔ Simple Login Access
            </div>
            """,
            unsafe_allow_html=True
        )
        st.sidebar.markdown("---")


        # 📱 How to Use
        st.sidebar.markdown(
            "<div class='section-title'>📱 How to Use</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown(
            """
            <div class='sidebar-text'>
            1️⃣ Login to the system<br>
            2️⃣ Select a movie<br>
            3️⃣ Click Recommend<br>
            4️⃣ Explore similar Bollywood movies
            </div>
            """,
            unsafe_allow_html=True
        )
        st.sidebar.markdown("---")


        # 👨‍💻 Developer
        st.sidebar.markdown(
            "<div class='section-title'>👨‍💻 Developer</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown(
            "<div class='sidebar-text'>Developed by Dev Varshney<br>AI/ML Enthusiast 🚀</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown("---")


        # 📞 Contact
        st.sidebar.markdown(
            "<div class='section-title'>📞 Contact</div>",
            unsafe_allow_html=True
        )
        st.sidebar.markdown(
            """
            <div class='sidebar-text'>
            📱 9058068999<br>
            📧 varshneyd110@gmail.com
            </div>
            """,
            unsafe_allow_html=True
        )
        st.sidebar.markdown("---")


        # 🇮🇳 Footer Image
        st.sidebar.image("flag.jpg")

def main_hollywood_sidebar():
        
        st.sidebar.markdown("""
        <style>
        .sidebar-banner {
            padding: 12px 15px;
            border-radius: 12px;
            background: linear-gradient(135deg, #ff9a00, #ff3c00);
            color: white;
            font-size: 20px;
            font-weight: bold;
            text-align: center;
            transition: all 0.4s ease;
            cursor: pointer;
            margin-bottom: 20px;
        }

        .sidebar-banner:hover {
            background: linear-gradient(135deg, #ff9a00, #ff3c00);
            color: black;
            transform: scale(1.05);
        }
        </style>

        <div class="sidebar-banner">
            🎬 Hollywood Recommender
        </div>
        """, unsafe_allow_html=True)

        st.sidebar.image("movie_9.png")  # apni image ka naam yaha daalna

        

        st.sidebar.markdown("## 👋 Welcome")
        st.sidebar.write("Explore AI-powered Hollywood Movie Recommendation System 🎬")
        st.sidebar.write("====================================")

        st.sidebar.markdown("## 🤖 About App")
        st.sidebar.write("This app recommends Hollywood movies using AI & Machine Learning.")
        st.sidebar.write("It suggests movies based on your interests, genres, ratings, and preferences.")
        st.sidebar.write("====================================")

        st.sidebar.markdown("## 🚀 Features")
        st.sidebar.write("✔ Personalized Hollywood Movie Recommendations")
        st.sidebar.write("✔ Similar Movie Suggestions")
        st.sidebar.write("✔ Trending, Popular & Top-Rated Movies")
        st.sidebar.write("✔ Fast & Intelligent AI Predictions")
        st.sidebar.write("====================================")

        st.sidebar.markdown("## 🎥 Recommendation Modes")
        st.sidebar.write("• Search by Movie Name")
        st.sidebar.write("• Get Similar Movies")
        st.sidebar.write("• Explore Trending & Blockbuster Movies")
        st.sidebar.write("• Genre-based Recommendations (Action, Sci-Fi, Thriller, etc.)")
        st.sidebar.write("====================================")

        st.sidebar.markdown("## ⚙️ How to Use?")
        st.sidebar.write("1. Enter or select a Hollywood movie name 🎬")
        st.sidebar.write("2. Click on 'Recommend Movies'")
        st.sidebar.write("3. Instantly get a list of similar Hollywood movies 🍿")
        st.sidebar.write("====================================")

        st.sidebar.markdown("## 🧠 Technologies Used")
        st.sidebar.write("• Machine Learning (Content-Based Filtering)")
        st.sidebar.write("• Pandas & NumPy")
        st.sidebar.write("• Python")
        st.sidebar.write("• Streamlit")
        st.sidebar.write("====================================")

        st.sidebar.markdown("## 🧑‍💻 Developer")
        st.sidebar.write("Made by: Dev Varshney")
        st.sidebar.write("AI/ML Enthusiast 🚀")
        st.sidebar.write("====================================")

        st.sidebar.markdown("## 📞 Contact")
        st.sidebar.write("Phone: 9058068999")
        st.sidebar.write("Email: varshneyd110@gmail.com")
        st.sidebar.write("====================================")


def login_hollywood_sidebar():
        
        
        st.sidebar.markdown("""
        <style>
        .sidebar-banner {
            padding: 12px 15px;
            border-radius: 12px;
            background: linear-gradient(135deg, #ff9a00, #ff3c00);
            color: white;
            font-size: 20px;
            font-weight: bold;
            text-align: center;
            transition: all 0.4s ease;
            cursor: pointer;
            margin-bottom: 20px;
        }

        .sidebar-banner:hover {
            background: linear-gradient(135deg, #ff9a00, #ff3c00);
            color: black;
            transform: scale(1.05);
        }
        </style>

        <div class="sidebar-banner">
            🎬 Hollywood Login Panel
        </div>
        """, unsafe_allow_html=True)


        # Image (apni generated image ka naam yaha daalna)
        st.sidebar.image("movie_6.png")

        # ------------------------------
        st.sidebar.title("About Project 🤖")
        st.sidebar.write("AI-powered Hollywood Movie Recommendation System 🎬")
        st.sidebar.write("Discover blockbuster hits, trending films, and top-rated Hollywood movies based on your taste.")
        st.sidebar.write("====================================")

        # ------------------------------
        st.sidebar.title("Features 🎯")
        st.sidebar.write("✔ Personalized Hollywood Movie Recommendations")
        st.sidebar.write("✔ Similar Movie Suggestions")
        st.sidebar.write("✔ Trending & Top Box Office Movies")
        st.sidebar.write("✔ Fast & Accurate AI Predictions")
        st.sidebar.write("====================================")

        # ------------------------------
        st.sidebar.title("Recommendation Modes 🎥")
        st.sidebar.write("• Search by Movie Name")
        st.sidebar.write("• Get Similar Hollywood Movies")
        st.sidebar.write("• Explore Trending & Popular Movies")
        st.sidebar.write("• Genre-based Suggestions (Action, Sci-Fi, Thriller, etc.)")
        st.sidebar.write("====================================")

        # ------------------------------
        st.sidebar.title("Libraries 🐍")
        st.sidebar.write("Pandas & NumPy")
        st.sidebar.write("Scikit-learn (ML Model)")
        st.sidebar.write("Requests (TMDB/OMDb API Calls)")
        st.sidebar.write("Streamlit")
        st.sidebar.write("====================================")

        # ------------------------------
        st.sidebar.title("Cloud ☁️💾")
        st.sidebar.write("Streamlit Cloud Deployment")
        st.sidebar.write("====================================")

        # ------------------------------
        st.sidebar.title("How It Works ⚙️")
        st.sidebar.write("1. Select or search a Hollywood movie 🎬")
        st.sidebar.write("2. Click on 'Recommend'")
        st.sidebar.write("3. Get similar Hollywood movies instantly 🍿")
        st.sidebar.write("====================================")

        # ------------------------------
        st.sidebar.title("About Developer 👨‍💻")
        st.sidebar.write("Dev Varshney")
        st.sidebar.write("AI/ML Enthusiast 🚀")
        st.sidebar.write("====================================")

        # ------------------------------
        st.sidebar.title("Contact 📞")
        st.sidebar.write("📱 9058068999")
        st.sidebar.write("📧 varshneyd110@gmail.com")
        st.sidebar.write("====================================")



# ✅ Default value set (first time only)
if "theme" not in st.session_state:
        st.session_state.theme = True   # 👈 True = Dark Mode default

    # Toggle (linked with session state)
theme = st.toggle("🌙 Dark Mode", value=st.session_state.theme)

    # Update state
st.session_state.theme = theme

    # Apply theme
if theme:
        # 🌙 DARK MODE
        st.markdown("""
        <style>
        .stApp {
            background-color: #0e1117;
            color: white;
        }
        </style>
        """, unsafe_allow_html=True)

else:
        # ☀️ LIGHT MODE
        st.markdown("""
        <style>
        .stApp {
            background-color: #ffffff;
            color: black;
        }
        </style>
        """, unsafe_allow_html=True)

import streamlit.components.v1 as components
import base64

def get_base64_image(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

img_base64 = get_base64_image("movie_11.png")

components.html(f"""
    <!DOCTYPE html>
    <html>
    <head>
    <style>

    .banner {{
        background-image: url("data:image/jpeg;base64,{img_base64}");
        background-size: cover;
        background-position: center;
        padding: 70px 20px;
        border-radius: 20px;
        text-align: center;
        color: white;
        position: relative;
    }}

    .banner::before {{
        content: "";
        position: absolute;
        inset: 0;
        background: rgba(0,0,0,0.6);
        border-radius: 20px;
    }}

    .banner-content {{
        position: relative;
        z-index: 2;
    }}

    .title {{
    font-size: 42px;
    font-weight: bold;
    background: linear-gradient(90deg, #ffcc70, #ff6b6b);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    transition: 0.3s;
}}

.title:hover {{
    transform: scale(1.05);
    background: linear-gradient(90deg, #00ffcc, #00c6ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}}

    .subtitle {{
        font-size: 18px;
        margin-top: 10px;
    }}

    .rotator {{
        height: 180px;
        overflow: hidden;
    }}

    .rotator-inner {{
        display: flex;
        flex-direction: row;
        width: 250%;
        animation: scrollLeft 8s linear infinite;
    }}

    .slide {{
        min-width: 50%;
        flex-shrink: 0;
        height: 180px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
    }}

    @keyframes scrollLeft {{
    0% {{
        transform: translateX(0);
    }}
    100% {{
        transform: translateX(-50%);
    }}
}}

    </style>
    </head>

    <body>

    <div class="banner">
        <div class="banner-content">

            <div class="rotator-inner">

                        <!-- ORIGINAL -->
                        <div class="slide">
                            <div class="title">🎬 Movie Recommendation System</div>
                            <div class="subtitle">Discover Movies You’ll Love with AI 🤖🍿</div>
                            <div id="clock"></div>
                        </div>

                        <div class="slide">
                            <div class="title">🎬 Movie Recommendation System</div>
                            <div class="subtitle">Get Personalized Suggestions Across Bollywood & Hollywood 🌍✨</div>
                            <div id="clock2"></div>
                        </div>

                        <!-- DUPLICATE (same content again) -->
                        <div class="slide">
                            <div class="title">🎬 Movie Recommendation System</div>
                            <div class="subtitle">Discover Movies You’ll Love with AI 🤖🍿</div>
                            <div id="clock3"></div>
                        </div>

                        <div class="slide">
                            <div class="title">🎬 Movie Recommendation System</div>
                            <div class="subtitle">Get Personalized Suggestions Across Bollywood & Hollywood 🌍✨</div>
                            <div id="clock4"></div>
                        </div>

                    </div>

        </div>
    </div>

    <script>
    function updateClock() {{
        var now = new Date();

        var options = {{
            weekday: 'long',
            day: '2-digit',
            month: 'short',
            year: 'numeric'
        }};

        var date = now.toLocaleDateString('en-IN', options);
        var time = now.toLocaleTimeString();

        var html = `
        <div style="
            font-size:30px;
            font-weight:bold;
            color:#00ffcc;
            text-shadow:0 0 10px #00ffcc, 0 0 20px #00ffcc;
            text-align:center;
        ">
        ⏰ ${{date}} ${{time}}
        </div>
        `;

        document.getElementById("clock").innerHTML = html;
        document.getElementById("clock2").innerHTML = html;
        document.getElementById("clock3").innerHTML = html;
        document.getElementById("clock4").innerHTML = html;
    }}

    setInterval(updateClock, 1000);
    updateClock();
    </script>

    </body>
    </html>
    """, height=300)

def mycleaning(text):
    import re
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9 ]', ' ', text)
    return text

model=joblib.load("hollywood_movie_model.pkl")
bolly_model=joblib.load("movie_model.pkl")



# ✅ NAVBAR
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🏠 Home",use_container_width=True):
        st.session_state.page = "home"

with col2:
    if st.button("🎬 Bollywood",use_container_width=True):
        st.session_state.page = "bollywood"

with col3:
    if st.button("🎥 Hollywood",use_container_width=True):
        st.session_state.page = "hollywood"


st.markdown("---")

# ✅ ROUTING SYSTEM

if st.session_state.page == "home":
    st.title("Movie dashboard")
    st.info("Choose a module above 👆")
    movie_sidebar()

elif st.session_state.page == "bollywood":

    blocked = (
        st.session_state.logged_in and 
        st.session_state.active_page != "bollywood"
    )

    if not st.session_state.logged_in:
        login_bollywood_sidebar()
    else:
        main_bollywood_sidebar()

    # Block UI
    if blocked:
        st.error("🚫 You are already logged into Hollywood Movie Recommendation System")
        st.info("👉 Please logout first to continue")

    else:
        run_bollywood_app()

elif st.session_state.page == "hollywood":

    blocked = (
        st.session_state.logged_in and 
        st.session_state.active_page != "hollywood"
    )
        
    if not st.session_state.logged_in:
        login_hollywood_sidebar()
    else:
        main_hollywood_sidebar()

    # ❗ Block UI
    if blocked:
        st.error("🚫 You are already logged into Bollywood Movie Recommendation System")
        st.info("👉 Please logout first to continue")

    else:
        # ✅ ONLY RUN WHEN NOT BLOCKED
        run_hollywood_app()



st.markdown("""
        <style>

        /* 🎯 All Buttons Styling */
        div.stButton > button {
            background: linear-gradient(90deg, #ff8008, #ffc837);
            color: white;
            font-size: 40px;
            font-weight: bold;
            padding: 18px 50px;
            border-radius: 12px;
            border: none;
            transition: all 0.3s ease;
            box-shadow: 0 6px 18px rgba(0, 114, 255, 0.4);
            width: 100%;
            margin-top: 20px;
        }

        /* 🔥 Hover Effect */
        div.stButton > button:hover {
            transform: translateY(-2px) scale(1.03);
            background: linear-gradient(90deg, #0072ff, #00c6ff);
            box-shadow: 0 10px 25px rgba(0, 114, 255, 0.6);
            font-size: 50px;
            font-weight: bold;
            padding: 20px 55px;
        }

        /* Click Effect */
        div.stButton > button:active {
            transform: scale(0.98);
        }

        </style>
        """, unsafe_allow_html=True)

st.markdown("""
<style>
@keyframes fadeText {
    0% {opacity: 0;}
    5% {opacity: 1;}
    12% {opacity: 1;}
    17% {opacity: 0;}
    100% {opacity: 0;}
}

.text-container {
    position: relative;
    height: 40px;
    text-align: left;
    color: #00c6ff;
    font-size: 22px;
    font-weight: bold;
    margin-top: 40px;
    overflow: hidden;
}

.text-container span {
    position: absolute;
    width: 100%;
    opacity: 0;
    animation: fadeText 16s linear infinite;
}

.text-container span:nth-child(1) { animation-delay: 0s; }
.text-container span:nth-child(2) { animation-delay: 2s; }
.text-container span:nth-child(3) { animation-delay: 4s; }
.text-container span:nth-child(4) { animation-delay: 6s; }
.text-container span:nth-child(5) { animation-delay: 8s; }
.text-container span:nth-child(6) { animation-delay: 10s; }
.text-container span:nth-child(7) { animation-delay: 12s; }
.text-container span:nth-child(8) { animation-delay: 14s; }
</style>

<div class="text-container">
    <span>🎬 Discover Movies You'll Love</span>
    <span>🍿 Get Personalized Recommendations</span>
    <span>🔥 Trending Bollywood & Hollywood Picks</span>
    <span>🎥 Explore Top Rated Movies</span>
    <span>⭐ Find Movies Based on Your Taste</span>
    <span>🎭 Dive Into Genres You Enjoy</span>
    <span>🤖 AI-Powered Movie Suggestions</span>
    <span>🎞️ Your Next Movie Night Starts Here</span>
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #1f4037, #99f2c8);
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        color: white;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
        margin-top: 40px;
    ">
        <h4>🎬 Movies in Database</h4>
        <h2>50K+</h2>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #141e30, #243b55);
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        color: white;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
        margin-top: 40px;
    ">
        <h4>⭐ Recommendation Accuracy</h4>
        <h2>95%</h2>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #42275a, #734b6d);
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        color: white;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
        margin-top: 40px;
    ">
        <h4>🍿 Movies Recommended</h4>
        <h2>20K+</h2>
    </div>
    """, unsafe_allow_html=True)













