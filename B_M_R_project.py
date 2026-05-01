import streamlit as st
import joblib
import pandas as pd
import re
import requests
import os
from PIL import Image



def  mycleaning(doc):
    return re.sub("[^a-zA-Z0-9 ]","",doc).lower()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "active_page" not in st.session_state:
    st.session_state.active_page = None


@st.cache_data
def fetch_poster(movie_id):

        file_path = f"posters_bolly/{movie_id}.jpg"

        # ✅ STEP 1: agar file already hai → check valid hai ya nahi
        if os.path.exists(file_path):
            try:
                img = Image.open(file_path)
                img.verify()   # 🔥 check corruption
                return file_path
            except:
                os.remove(file_path)  # ❌ corrupt file delete

        # ✅ STEP 2: API call
        api = f"http://www.omdbapi.com/?i={movie_id}&apikey=d0402da7"

        try:
            resp = requests.get(api, timeout=10)
            data = resp.json()

            poster_url = data.get("Poster")

            if not poster_url or poster_url == "N/A":
                return "no_poster_2.png"

            img_resp = requests.get(poster_url, timeout=10)

            # ❌ agar image nahi hai
            if img_resp.status_code != 200:
                return "no_poster_2.png"

            if "image" not in img_resp.headers.get("Content-Type", ""):
                return "no_poster_2.png"

            # 🔥 IMPORTANT: PIL se verify BEFORE saving
            from io import BytesIO
            try:
                img = Image.open(BytesIO(img_resp.content))
                img.verify()
            except:
                return "no_poster_2.png"

            # 💾 SAVE only valid image
            with open(file_path, "wb") as f:
                f.write(img_resp.content)

            return file_path

        except Exception as e:
            print("Error:", e)

        return "no_poster_2.png"




df=joblib.load("dataset.pkl")
bolly_model=joblib.load("movie_model.pkl")

import __main__
__main__.mycleaning = mycleaning

bolly_tv=joblib.load("movie_vectorizer.pkl")


def run_bollywood_app():


    def login_bollywood_page():

        # ✅ Default value set (first time only)
        if "theme" not in st.session_state:
            st.session_state.theme = True   # 👈 True = Dark Mode default

        # Toggle (linked with session state)
        theme = st.toggle("🌙 Dark Mode", value=st.session_state.theme,key="bollywood_toggle")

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

        img_base64 = get_base64_image("movie_3.png")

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
                                <div class="title">🎬 Bollywood Movie Recommendation System</div>
                                <div class="subtitle">🔥 Explore Trending, Popular & Top-Rated Films</div>
                                <div id="clock"></div>
                            </div>

                            <div class="slide">
                                <div class="title">🎬 Bollywood Movie Recommendation System</div>
                                <div class="subtitle">🎥 Smart AI Recommends Movies You'll Love Instantly</div>
                                <div id="clock2"></div>
                            </div>

                            <!-- DUPLICATE (same content again) -->
                            <div class="slide">
                                <div class="title">🎬 Bollywood Movie Recommendation System</div>
                                <div class="subtitle">🔥 Explore Trending, Popular & Top-Rated Films</div>
                                <div id="clock3"></div>
                            </div>

                            <div class="slide">
                                <div class="title">🎬 Bollywood Movie Recommendation System</div>
                                <div class="subtitle">🎥 Smart AI Recommends Movies You'll Love Instantly</div>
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

        

        # 🔐 Login Box
        st.markdown("## 🔐 Login to Continue")

        st.write("\n")
        st.write("### 👤 Enter Username")
        username = st.text_input("",placeholder="please type User Name ......")
        st.write("### 🔑 Enter Password")
        password = st.text_input("", type="password",placeholder="please type Password ......")

        # 🔘 Buttons side by side
        col1, col2 , col3= st.columns(3)

        # 1️⃣ Login Button
        with col2:
            if st.button("Login"):
                if username =="admin" and password =="1234":
                    st.session_state.logged_in = True
                    st.session_state.active_page = "bollywood"
                    st.session_state.user = username
                    st.success(f"Welcome {username} 🎉")
                    st.rerun()
                else:
                    st.error("Wrong Username/Password ❌")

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

            /* Input box styling */
            .stTextInput > div > div > input {
                background: linear-gradient(135deg, #1f1f2e, #2c2c54);
                color: #ffffff;
                font-size: 20px;
                padding: 12px;
                border-radius: 12px;
                border: 2px solid #00c6ff;
                outline: none;
                transition: all 0.4s ease;
            }

            /* Placeholder color */
            .stTextInput > div > div > input::placeholder {
                color: #bbbbbb;
                font-size: 16px;
            }

            /* Hover effect */
            .stTextInput > div > div > input:hover {
                border: 2px solid #00f2fe;
                box-shadow: 0 0 10px #00c6ff;
            }

            /* Focus (click) effect 🔥 */
            .stTextInput > div > div > input:focus {
                border: 2px solid #00f2fe;
                box-shadow: 0 0 15px #00f2fe, 0 0 25px #00c6ff;
                background: linear-gradient(135deg, #141e30, #243b55);
            }

            </style>
            """, unsafe_allow_html=True)





    def main_bollywood_page():

        col1,col2,col3,col4=st.columns(4)

        with col4:
            if st.button("Logout",key="b2",use_container_width=True):
                st.session_state.clear()
                st.rerun()

        

        # ✅ Default value set (first time only)
        if "theme" not in st.session_state:
            st.session_state.theme = True   # 👈 True = Dark Mode default

        # Toggle (linked with session state)
        theme = st.toggle("🌙 Dark Mode", value=st.session_state.theme,key="bollywood_main_toggle")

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

        img_base64 = get_base64_image("movie_1.png")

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
                                <div class="title">🎬 Bollywood Movie Recommendation System</div>
                                <div class="subtitle">🤖 Get Personalized Movie Suggestions Instantly</div>
                                <div id="clock"></div>
                            </div>

                            <div class="slide">
                                <div class="title">🎬 Bollywood Movie Recommendation System</div>
                                <div class="subtitle">🍿 Discover Movies Based on Your Taste</div>
                                <div id="clock2"></div>
                            </div>

                            <!-- DUPLICATE (same content again) -->
                            <div class="slide">
                                <div class="title">🎬 Bollywood Movie Recommendation System</div>
                                <div class="subtitle">🤖 Get Personalized Movie Suggestions Instantly</div>
                                <div id="clock3"></div>
                            </div>

                            <div class="slide">
                                <div class="title">🎬 Bollywood Movie Recommendation System</div>
                                <div class="subtitle">🍿 Discover Movies Based on Your Taste</div>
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


        movie=st.selectbox("Select a Movies",df.name)

        

        if st.button("Recommendation",key="R1"):

            if movie:
                index=df[df.name==movie].index[0]

                vector=bolly_tv.transform([df.loc[index].values[2]])
                distances,indexes=bolly_model.kneighbors(vector,n_neighbors=7)

                mname=df.loc[indexes[0][1:]].name.values
                mid=df.loc[indexes[0][1:]].movie_id.values

                cols = st.columns(3)   # 👈 create first row (3 columns)

                for row in range(0, len(mname), 3):

                    cols = st.columns(3)


                    for col, m, i in zip(cols, mname[row:row+3], mid[row:row+3]):
                        

                        with col:
                            st.markdown(f"**{m}**")

                            # ✅ NEW CLEAN CALL
                            poster_url = fetch_poster(i)
                            st.image(poster_url, use_container_width=True)

    if st.session_state.logged_in == False:
        login_bollywood_page()
    else:
        main_bollywood_page()
            
