import streamlit as st
import sqlite3
import time
import hashlib
from datetime import datetime
import base64
import random

# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================
st.set_page_config(
    page_title="Midnight Diary",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# 2. HTML BINTANG & PARTIKEL (TETAP UTUH)
# ==========================================
stars_html_manual = """
<div class="bg-star" style="left: 62%; top: 15%; width: 2.9px; height: 2.9px; animation: bgTwinkle 7.6s ease-in-out 2.5s infinite alternate;"></div>
<div class="bg-star" style="left: 48%; top: 22%; width: 1.5px; height: 1.5px; animation: bgTwinkle 4.8s ease-in-out 4.4s infinite alternate;"></div>
<div class="bg-star" style="left: 64%; top: 13%; width: 1.6px; height: 1.6px; animation: bgTwinkle 5.9s ease-in-out 2.2s infinite alternate;"></div>
<div class="bg-star" style="left: 83%; top: 70%; width: 1.5px; height: 1.5px; animation: bgTwinkle 6.4s ease-in-out 1.0s infinite alternate;"></div>
<div class="bg-star" style="left: 44%; top: 31%; width: 2.6px; height: 2.6px; animation: bgTwinkle 3.1s ease-in-out 2.6s infinite alternate;"></div>
<div class="bg-star" style="left: 1%; top: 58%; width: 2.9px; height: 2.9px; animation: bgTwinkle 6.0s ease-in-out 4.7s infinite alternate;"></div>
<div class="bg-star" style="left: 95%; top: 92%; width: 1.3px; height: 1.3px; animation: bgTwinkle 3.4s ease-in-out 2.9s infinite alternate;"></div>
<div class="bg-star" style="left: 90%; top: 2%; width: 1.1px; height: 1.1px; animation: bgTwinkle 6.4s ease-in-out 4.0s infinite alternate;"></div>
<div class="bg-star" style="left: 76%; top: 73%; width: 1.3px; height: 1.3px; animation: bgTwinkle 7.8s ease-in-out 0.9s infinite alternate;"></div>
<div class="bg-star" style="left: 29%; top: 15%; width: 1.5px; height: 1.5px; animation: bgTwinkle 3.2s ease-in-out 2.1s infinite alternate;"></div>
<div class="bg-star" style="left: 84%; top: 49%; width: 2.2px; height: 2.2px; animation: bgTwinkle 4.0s ease-in-out 0.5s infinite alternate;"></div>
<div class="bg-star" style="left: 99%; top: 38%; width: 1.8px; height: 1.8px; animation: bgTwinkle 6.0s ease-in-out 2.3s infinite alternate;"></div>
<div class="bg-star" style="left: 21%; top: 99%; width: 2.5px; height: 2.5px; animation: bgTwinkle 4.9s ease-in-out 2.9s infinite alternate;"></div>
<div class="bg-star" style="left: 22%; top: 56%; width: 1.2px; height: 1.2px; animation: bgTwinkle 7.1s ease-in-out 0.7s infinite alternate;"></div>
<div class="bg-star" style="left: 14%; top: 44%; width: 1.6px; height: 1.6px; animation: bgTwinkle 7.2s ease-in-out 3.5s infinite alternate;"></div>
<div class="bg-star" style="left: 56%; top: 34%; width: 2.2px; height: 2.2px; animation: bgTwinkle 7.3s ease-in-out 2.7s infinite alternate;"></div>
<div class="bg-star" style="left: 5%; top: 19%; width: 1.6px; height: 1.6px; animation: bgTwinkle 7.9s ease-in-out 4.2s infinite alternate;"></div>
<div class="bg-star" style="left: 53%; top: 34%; width: 2.9px; height: 2.9px; animation: bgTwinkle 3.8s ease-in-out 4.9s infinite alternate;"></div>
<div class="bg-star" style="left: 42%; top: 85%; width: 1.1px; height: 1.1px; animation: bgTwinkle 5.8s ease-in-out 3.1s infinite alternate;"></div>
<div class="bg-star" style="left: 42%; top: 65%; width: 2.5px; height: 2.5px; animation: bgTwinkle 5.8s ease-in-out 3.6s infinite alternate;"></div>
<div class="bg-star" style="left: 47%; top: 69%; width: 1.9px; height: 1.9px; animation: bgTwinkle 7.5s ease-in-out 1.8s infinite alternate;"></div>
<div class="bg-star" style="left: 20%; top: 51%; width: 1.0px; height: 1.0px; animation: bgTwinkle 7.4s ease-in-out 2.9s infinite alternate;"></div>
<div class="bg-star" style="left: 90%; top: 82%; width: 1.8px; height: 1.8px; animation: bgTwinkle 6.2s ease-in-out 2.6s infinite alternate;"></div>
<div class="bg-star" style="left: 26%; top: 35%; width: 2.5px; height: 2.5px; animation: bgTwinkle 5.4s ease-in-out 4.4s infinite alternate;"></div>
<div class="bg-star" style="left: 17%; top: 87%; width: 2.1px; height: 2.1px; animation: bgTwinkle 4.9s ease-in-out 2.4s infinite alternate;"></div>
<div class="bg-star" style="left: 53%; top: 38%; width: 1.2px; height: 1.2px; animation: bgTwinkle 7.1s ease-in-out 3.0s infinite alternate;"></div>
<div class="bg-star" style="left: 99%; top: 49%; width: 2.7px; height: 2.7px; animation: bgTwinkle 4.3s ease-in-out 1.5s infinite alternate;"></div>
<div class="bg-star" style="left: 35%; top: 41%; width: 2.9px; height: 2.9px; animation: bgTwinkle 5.5s ease-in-out 4.0s infinite alternate;"></div>
<div class="bg-star" style="left: 69%; top: 52%; width: 2.8px; height: 2.8px; animation: bgTwinkle 3.1s ease-in-out 3.5s infinite alternate;"></div>
<div class="bg-star" style="left: 6%; top: 61%; width: 2.6px; height: 2.6px; animation: bgTwinkle 3.3s ease-in-out 4.0s infinite alternate;"></div>
<div class="bg-star" style="left: 7%; top: 42%; width: 1.2px; height: 1.2px; animation: bgTwinkle 6.3s ease-in-out 3.3s infinite alternate;"></div>
<div class="bg-star" style="left: 21%; top: 45%; width: 2.7px; height: 2.7px; animation: bgTwinkle 3.6s ease-in-out 2.2s infinite alternate;"></div>
<div class="bg-star" style="left: 4%; top: 53%; width: 1.7px; height: 1.7px; animation: bgTwinkle 3.3s ease-in-out 1.6s infinite alternate;"></div>
<div class="bg-star" style="left: 16%; top: 86%; width: 2.4px; height: 2.4px; animation: bgTwinkle 3.2s ease-in-out 3.2s infinite alternate;"></div>
<div class="bg-star" style="left: 43%; top: 63%; width: 1.8px; height: 1.8px; animation: bgTwinkle 3.7s ease-in-out 3.6s infinite alternate;"></div>
<div class="bg-star" style="left: 34%; top: 86%; width: 1.3px; height: 1.3px; animation: bgTwinkle 5.3s ease-in-out 4.4s infinite alternate;"></div>
<div class="bg-star" style="left: 49%; top: 65%; width: 2.6px; height: 2.6px; animation: bgTwinkle 3.9s ease-in-out 1.9s infinite alternate;"></div>
<div class="bg-star" style="left: 86%; top: 47%; width: 2.6px; height: 2.6px; animation: bgTwinkle 7.1s ease-in-out 4.2s infinite alternate;"></div>
<div class="bg-star" style="left: 73%; top: 16%; width: 1.9px; height: 1.9px; animation: bgTwinkle 5.8s ease-in-out 0.1s infinite alternate;"></div>
<div class="bg-star" style="left: 23%; top: 88%; width: 1.2px; height: 1.2px; animation: bgTwinkle 4.5s ease-in-out 3.8s infinite alternate;"></div>
<div class="bg-star" style="left: 48%; top: 72%; width: 1.8px; height: 1.8px; animation: bgTwinkle 6.6s ease-in-out 1.2s infinite alternate;"></div>
<div class="bg-star" style="left: 70%; top: 10%; width: 1.1px; height: 1.1px; animation: bgTwinkle 6.5s ease-in-out 5.0s infinite alternate;"></div>
<div class="bg-star" style="left: 67%; top: 81%; width: 2.6px; height: 2.6px; animation: bgTwinkle 3.3s ease-in-out 1.9s infinite alternate;"></div>
<div class="bg-star" style="left: 54%; top: 52%; width: 2.3px; height: 2.3px; animation: bgTwinkle 3.4s ease-in-out 2.9s infinite alternate;"></div>
<div class="bg-star" style="left: 69%; top: 61%; width: 1.9px; height: 1.9px; animation: bgTwinkle 3.7s ease-in-out 4.0s infinite alternate;"></div>
<div class="bg-star" style="left: 31%; top: 30%; width: 2.7px; height: 2.7px; animation: bgTwinkle 7.3s ease-in-out 4.4s infinite alternate;"></div>
<div class="bg-star" style="left: 92%; top: 79%; width: 1.6px; height: 1.6px; animation: bgTwinkle 4.3s ease-in-out 4.3s infinite alternate;"></div>
<div class="bg-star" style="left: 30%; top: 30%; width: 2.5px; height: 2.5px; animation: bgTwinkle 3.4s ease-in-out 2.5s infinite alternate;"></div>
<div class="bg-star" style="left: 24%; top: 19%; width: 1.4px; height: 1.4px; animation: bgTwinkle 7.8s ease-in-out 3.0s infinite alternate;"></div>
<div class="bg-star" style="left: 61%; top: 7%; width: 1.7px; height: 1.7px; animation: bgTwinkle 5.9s ease-in-out 3.9s infinite alternate;"></div>
<div class="bg-star" style="left: 56%; top: 30%; width: 2.8px; height: 2.8px; animation: bgTwinkle 6.5s ease-in-out 4.0s infinite alternate;"></div>
<div class="bg-star" style="left: 17%; top: 14%; width: 1.8px; height: 1.8px; animation: bgTwinkle 7.5s ease-in-out 3.7s infinite alternate;"></div>
<div class="bg-star" style="left: 65%; top: 79%; width: 2.2px; height: 2.2px; animation: bgTwinkle 6.2s ease-in-out 2.2s infinite alternate;"></div>
<div class="bg-star" style="left: 65%; top: 62%; width: 2.5px; height: 2.5px; animation: bgTwinkle 6.4s ease-in-out 1.9s infinite alternate;"></div>
<div class="bg-star" style="left: 29%; top: 50%; width: 2.4px; height: 2.4px; animation: bgTwinkle 6.9s ease-in-out 1.4s infinite alternate;"></div>
<div class="bg-star" style="left: 67%; top: 51%; width: 2.7px; height: 2.7px; animation: bgTwinkle 6.1s ease-in-out 0.7s infinite alternate;"></div>
<div class="bg-star" style="left: 60%; top: 76%; width: 2.6px; height: 2.6px; animation: bgTwinkle 4.2s ease-in-out 4.2s infinite alternate;"></div>
<div class="bg-star" style="left: 69%; top: 31%; width: 1.2px; height: 1.2px; animation: bgTwinkle 4.3s ease-in-out 1.5s infinite alternate;"></div>
<div class="bg-star" style="left: 87%; top: 75%; width: 1.6px; height: 1.6px; animation: bgTwinkle 4.7s ease-in-out 4.2s infinite alternate;"></div>
<div class="bg-star" style="left: 73%; top: 94%; width: 2.8px; height: 2.8px; animation: bgTwinkle 4.1s ease-in-out 5.0s infinite alternate;"></div>
<div class="bg-star" style="left: 48%; top: 24%; width: 2.0px; height: 2.0px; animation: bgTwinkle 8.0s ease-in-out 3.8s infinite alternate;"></div>
<div class="bg-star" style="left: 64%; top: 72%; width: 1.7px; height: 1.7px; animation: bgTwinkle 4.7s ease-in-out 2.2s infinite alternate;"></div>
<div class="bg-star" style="left: 14%; top: 3%; width: 2.1px; height: 2.1px; animation: bgTwinkle 3.9s ease-in-out 1.8s infinite alternate;"></div>
<div class="bg-star" style="left: 82%; top: 77%; width: 2.9px; height: 2.9px; animation: bgTwinkle 5.7s ease-in-out 3.8s infinite alternate;"></div>
<div class="bg-star" style="left: 86%; top: 67%; width: 1.9px; height: 1.9px; animation: bgTwinkle 4.8s ease-in-out 1.9s infinite alternate;"></div>
<div class="bg-star" style="left: 28%; top: 26%; width: 2.5px; height: 2.5px; animation: bgTwinkle 3.4s ease-in-out 1.1s infinite alternate;"></div>
<div class="bg-star" style="left: 93%; top: 54%; width: 1.0px; height: 1.0px; animation: bgTwinkle 4.5s ease-in-out 1.5s infinite alternate;"></div>
<div class="bg-star" style="left: 70%; top: 27%; width: 1.3px; height: 1.3px; animation: bgTwinkle 5.7s ease-in-out 1.0s infinite alternate;"></div>
<div class="bg-star" style="left: 1%; top: 16%; width: 1.5px; height: 1.5px; animation: bgTwinkle 3.4s ease-in-out 4.2s infinite alternate;"></div>
<div class="bg-star" style="left: 5%; top: 27%; width: 2.0px; height: 2.0px; animation: bgTwinkle 4.9s ease-in-out 0.2s infinite alternate;"></div>
"""

# ==========================================
# 3. CSS DESIGN (UPDATED: LOGIC ANIMASI TERPISAH)
# ==========================================
css_style = """
<style>
    /* IMPORT FONTS */
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700&family=Quicksand:wght@300;400;600&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Quicksand', sans-serif;
        color: #e0e0e0;
    }

    .stApp {
        background: linear-gradient(135deg, #050505 0%, #1a0b2e 60%, #120524 100%);
        background-attachment: fixed;
    }

    /* BACKGROUND STARS */
    .bg-star {
        position: fixed;
        background: white;
        border-radius: 50%;
        box-shadow: 0 0 4px #d0a9f5;
        z-index: 0;
        pointer-events: none;
    }
    @keyframes bgTwinkle {
        0% { opacity: 0.2; transform: scale(1); box-shadow: 0 0 2px #d0a9f5; }
        100% { opacity: 0.9; transform: scale(1.4); box-shadow: 0 0 8px #fff; }
    }

    /* --- ANIMASI DUST --- */
    @keyframes gentleFloatSlow {
        0% { opacity: 0; transform: translateY(10px) scale(0.2); }
        30% { opacity: 0.6; transform: translateY(-10px) scale(1); } 
        60% { opacity: 0.6; transform: translateY(-40px) scale(1); } 
        100% { opacity: 0; transform: translateY(-80px) scale(0.5); }
    }
    .soft-sparkle {
        position: fixed; width: 6px; height: 6px;
        background: radial-gradient(circle, #fff 0%, transparent 70%);
        border-radius: 50%; box-shadow: 0 0 10px rgba(255, 215, 0, 0.5);
        z-index: 9999; pointer-events: none; opacity: 0;
    }

    /* --- ANIMASI CURTAIN 2 FASE --- */
    
    /* FASE 1: STATUS ANIMATING (Menutup Penuh) */
    .magic-curtain-static {
        position: absolute; left: 0; right: 0; top: 0; bottom: 0;
        background: linear-gradient(180deg, #240046 0%, #10002b 100%);
        z-index: 100; border-radius: 15px;
        display: flex; align-items: center; justify-content: center;
        border: 1px solid rgba(255, 215, 0, 0.3);
    }
    .magic-curtain-static::after {
        content: '🔓'; font-size: 3rem; filter: drop-shadow(0 0 10px gold);
    }

    /* FASE 2: STATUS UNLOCKED (Naik ke Atas) */
    @keyframes curtainSlideUp {
        0% { height: 100%; top: 0; opacity: 1; border-radius: 15px; }
        30% { height: 100%; top: 0; opacity: 1; }
        100% { height: 0%; top: 0; opacity: 0; border-radius: 15px 15px 0 0; }
    }
    
    .magic-curtain-active {
        position: absolute; left: 0; right: 0;
        background: linear-gradient(180deg, #240046 0%, #10002b 100%);
        z-index: 99; border-radius: 15px;
        /* Animasi 2.5 detik sesuai permintaan */
        animation: curtainSlideUp 2.5s cubic-bezier(0.77, 0, 0.175, 1) forwards;
        pointer-events: none;
        display: flex; align-items: center; justify-content: center;
        border: 1px solid rgba(255, 215, 0, 0.2);
        overflow: hidden;
    }

    /* --- ANIMASI DROPDOWN & FADE --- */
    @keyframes expandDropdown {
        0% { opacity: 0; transform: translateY(-40px); max-height: 0px !important; margin-bottom: -40px; }
        30% { opacity: 0.2; }
        100% { opacity: 1; transform: translateY(0); max-height: 2000px !important; margin-bottom: 0px; }
    }
    
    @keyframes foldUp {
        0% { opacity: 0; transform: scale(0.95); }
        100% { opacity: 1; transform: scale(1); }
    }

    @keyframes shakeWarning {
        0%, 100% { transform: translateX(0); border-color: rgba(138, 43, 226, 0.15); }
        25% { transform: translateX(-5px); border-color: rgba(255, 0, 0, 0.5); }
        75% { transform: translateX(5px); border-color: rgba(255, 0, 0, 0.5); }
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        transition: all 0.5s ease;
        overflow: hidden !important; 
        position: relative;
        z-index: 2;
    }

    div[data-testid="stVerticalBlockBorderWrapper"]:has(.marker-unlocked) {
        animation: expandDropdown 1.2s cubic-bezier(0.16, 1, 0.3, 1) forwards;
        border-left: 3px solid #b388eb; 
    }

    div[data-testid="stVerticalBlockBorderWrapper"]:has(.marker-locked) {
        animation: foldUp 1.0s ease-out forwards;
    }

    div[data-testid="stVerticalBlockBorderWrapper"]:has(.marker-delete) {
        animation: shakeWarning 0.8s ease-in-out forwards;
        background: rgba(60, 0, 0, 0.5);
    }

    div[data-testid="stVerticalBlock"] > div[data-testid="stVerticalBlock"] {
        background: rgba(20, 10, 30, 0.65);
        backdrop-filter: blur(15px);
        -webkit-backdrop-filter: blur(15px);
        border: 1px solid rgba(138, 43, 226, 0.15);
        border-radius: 15px;
        padding: 30px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.6);
        transition: transform 0.3s ease;
        position: relative; z-index: 2;
    }
    
    .stTextArea textarea[disabled] {
        color: #ffffff !important; -webkit-text-fill-color: #ffffff !important;
        opacity: 1 !important; background-color: transparent !important; border: none !important;
        font-weight: 500 !important; text-shadow: 0 0 5px rgba(0,0,0,0.5);
    }
    .stTextInput input, .stTextArea textarea {
        background-color: rgba(0, 0, 0, 0.5) !important;
        border: 1px solid rgba(100, 100, 100, 0.3) !important;
        color: #f0f0f0 !important; border-radius: 8px !important;
    }
    div.stButton > button {
        background: linear-gradient(135deg, #3c096c 0%, #7b2cbf 100%) !important;
        color: white !important; border: 1px solid rgba(255,255,255,0.1) !important;
        border-radius: 50px !important; padding: 0.7rem 2.5rem !important;
        font-weight: 700 !important; letter-spacing: 1px !important;
        box-shadow: 0 5px 15px rgba(0,0,0,0.3) !important;
        transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
    }
    div.stButton > button:hover {
        transform: scale(1.05) translateY(-3px) !important;
        box-shadow: 0 10px 25px rgba(123, 44, 191, 0.6) !important;
    }

    .title-elegant {
        font-family: 'Playfair Display', serif; font-size: 3.5rem; font-weight: 700;
        background: linear-gradient(to right, #e0aaef, #f0f0f0); 
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        text-align: center; text-shadow: 0 0 30px rgba(100, 0, 150, 0.5);
        position: relative; z-index: 2;
    }
    .subtitle-elegant {
        text-align: center; font-family: 'Quicksand'; color: #a0a0a0; letter-spacing: 3px; font-size: 0.9rem; margin-bottom: 40px; text-transform: uppercase; position: relative; z-index: 2;
    }
</style>
"""

st.markdown(css_style + stars_html_manual, unsafe_allow_html=True)

# ==========================================
# 4. DATABASE & LOGIC
# ==========================================
def init_db():
    conn = sqlite3.connect('private_diary_final_v15_separate_anim.db', check_same_thread=False)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS diary_entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            title TEXT,
            encrypted_content TEXT,
            key_hash TEXT,
            image_blob BLOB
        )
    ''')
    conn.commit()
    return conn

conn = init_db()
c = conn.cursor()

def hash_password(password): return hashlib.sha256(password.encode()).hexdigest()
def vigenere_encrypt(plaintext, key):
    key = key.upper()
    res = []
    idx = 0
    for char in plaintext:
        if char.isalpha():
            shift = ord(key[idx % len(key)]) - ord('A')
            base = ord('A') if char.isupper() else ord('a')
            res.append(chr((ord(char) - base + shift) % 26 + base))
            idx += 1
        else: res.append(char)
    return "".join(res)
def vigenere_decrypt(ciphertext, key):
    key = key.upper()
    res = []
    idx = 0
    for char in ciphertext:
        if char.isalpha():
            shift = ord(key[idx % len(key)]) - ord('A')
            base = ord('A') if char.isupper() else ord('a')
            res.append(chr((ord(char) - base - shift) % 26 + base))
            idx += 1
        else: res.append(char)
    return "".join(res)

def show_elegant_dust():
    sparkles = ""
    colors = ["#FFD700", "#D8BFD8", "#F0F8FF", "#E6E6FA", "#FFFFFF", "#ADD8E6"] 
    # JUMLAH PARTIKEL 300
    for _ in range(300): 
        left = random.randint(0, 100)
        top = random.randint(10, 100)
        dur = random.uniform(3.0, 7.0) 
        delay = random.uniform(0, 2.5)
        color = random.choice(colors)
        size = random.uniform(2, 6)
        sparkles += f"""<div class="soft-sparkle" style="left:{left}%; top:{top}%; width:{size}px; height:{size}px; background:{color}; animation: gentleFloatSlow {dur}s ease-in-out {delay}s forwards;"></div>"""
    st.markdown(sparkles, unsafe_allow_html=True)

# ==========================================
# 5. HEADER
# ==========================================
st.markdown('<div class="title-elegant">Midnight Diary</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle-elegant">Your Secret Universe</div>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns([2, 1, 1, 2])
with col2:
    if st.button("✨ New Entry", use_container_width=True):
        st.session_state['page'] = 'write'
        st.session_state['anim_key'] = int(time.time()) 
        st.rerun()
with col3:
    if st.button("🌙 Memories", use_container_width=True):
        st.session_state['page'] = 'gallery'
        st.session_state['anim_key'] = int(time.time()) 
        st.rerun()

if 'page' not in st.session_state: st.session_state['page'] = 'write'
if 'anim_key' not in st.session_state: st.session_state['anim_key'] = 0

st.write("") 

# ==========================================
# 6. PAGE: WRITE
# ==========================================
if st.session_state['page'] == 'write':
    with st.container(border=True, key=f"write_container_{st.session_state['anim_key']}"):
        st.markdown('<div class="marker-unlocked" style="display:none"></div>', unsafe_allow_html=True)
        
        c_img, c_form = st.columns([1, 1.8], gap="large")
        with c_img:
            st.markdown("<h5 style='color:#e0aaef; font-family:Playfair Display;'>Visual Memory</h5>", unsafe_allow_html=True)
            uploaded_file = st.file_uploader("Upload", type=['jpg', 'png'], label_visibility="collapsed")
            if uploaded_file:
                st.image(uploaded_file, caption="Preview", use_container_width=True)
            else:
                st.markdown("""<div style="height:280px; border:2px dashed rgba(255,255,255,0.1); border-radius:15px; display:flex; flex-direction:column; align-items:center; justify-content:center; color:rgba(255,255,255,0.3); text-align:center;"><span style="font-size:2.5rem;">📷</span><p style="margin-top:10px; font-size:0.9rem;">No photo selected</p></div>""", unsafe_allow_html=True)

        with c_form:
            st.markdown("<h5 style='color:#e0aaef; font-family:Playfair Display;'>Dear Diary...</h5>", unsafe_allow_html=True)
            title = st.text_input("Title", placeholder="Judul malam ini...", label_visibility="collapsed")
            content = st.text_area("Content", height=300, placeholder="Tuliskan rahasiamu...", label_visibility="collapsed")
            st.markdown("<h5 style='color:#e0aaef; font-size:1rem; margin-top:10px;'>Lock it 🔒</h5>", unsafe_allow_html=True)
            cp, cb = st.columns([2, 1])
            with cp:
                key = st.text_input("Key", type="password", placeholder="Password rahasia", label_visibility="collapsed")
            with cb:
                if st.button("SAVE STORY ✨", use_container_width=True):
                    if not title or not content or not key:
                        st.warning("Data tidak lengkap.")
                    else:
                        with st.spinner("Menyimpan..."):
                            time.sleep(0.8)
                            blob = uploaded_file.read() if uploaded_file else None
                            enc = vigenere_encrypt(content, key)
                            phash = hash_password(key)
                            tgl = datetime.now().strftime("%d %B %Y • %H:%M")
                            c.execute('INSERT INTO diary_entries (timestamp, title, encrypted_content, key_hash, image_blob) VALUES (?,?,?,?,?)', (tgl, title, enc, phash, blob))
                            conn.commit()
                            show_elegant_dust()
                            st.toast("Tersimpan dengan Damai.", icon="✨")
                            time.sleep(2) 
                            st.session_state['page'] = 'gallery'
                            st.rerun()

# ==========================================
# 7. PAGE: GALLERY (LOGIKA ANIMASI TERPISAH)
# ==========================================
elif st.session_state['page'] == 'gallery':
    
    with st.container(border=False, key=f"gallery_main_{st.session_state['anim_key']}"):
        cs1, cs2 = st.columns([3, 1])
        with cs2:
            search = st.text_input("Search", placeholder="Cari...", label_visibility="collapsed")

        query_sql = 'SELECT id, timestamp, title, encrypted_content, key_hash, image_blob FROM diary_entries'
        if search:
            c.execute(query_sql + " WHERE title LIKE ? ORDER BY id DESC", ('%'+search+'%',))
        else:
            c.execute(query_sql + " ORDER BY id DESC")
        rows = c.fetchall()

        if not rows:
            st.markdown("<div style='text-align:center; padding:50px; color:rgba(255,255,255,0.3); position:relative; z-index:2;'>Belum ada cerita.</div>", unsafe_allow_html=True)

        for row in rows:
            did, dtime, dtitle, dcontent, dhash, dimg = row
            kst = f"st_{did}" 
            kpm = f"pm_{did}"
            del_mode = f"del_{did}" 
            ver_key = f"ver_{did}" 
            
            # INISIALISASI STATE
            if kst not in st.session_state: st.session_state[kst] = "LOCKED"
            if del_mode not in st.session_state: st.session_state[del_mode] = False
            if ver_key not in st.session_state: st.session_state[ver_key] = 0

            # --- LOGIKA OTOMATIS: TRANSISI DARI ANIMATING -> UNLOCKED ---
            # Jika status 'ANIMATING_OPEN', kita biarkan Streamlit merender 'Tirai Tertutup' dulu,
            # lalu kita sleep sebentar (0.1s) agar user 'melihat' tirai itu ada,
            # lalu kita ubah jadi 'UNLOCKED' dan rerun.
            # Saat rerun jadi 'UNLOCKED', CSS animation 'curtainSlideUp' akan jalan.
            if st.session_state[kst] == "ANIMATING_OPEN":
                 time.sleep(0.2) # Jeda super singkat biar tirai statis sempat ter-render
                 st.session_state[kst] = "UNLOCKED"
                 st.session_state[ver_key] += 1
                 st.rerun()

            marker_class = "marker-locked"
            if st.session_state[del_mode]:
                marker_class = "marker-delete"
            elif st.session_state[kst] == "UNLOCKED" or st.session_state[kst] == "EDITING":
                marker_class = "marker-unlocked"
            
            dynamic_key = f"card_{did}_{st.session_state[kst]}_{st.session_state[del_mode]}_{st.session_state[ver_key]}"

            with st.container(border=True, key=dynamic_key):
                
                # 1. TAMPILKAN TIRAI STATIS (Menutup Penuh) SAAT FASE 'ANIMATING_OPEN'
                if st.session_state[kst] == "ANIMATING_OPEN":
                     st.markdown('<div class="magic-curtain-static"></div>', unsafe_allow_html=True)

                # 2. TAMPILKAN TIRAI GERAK (Naik) SAAT BARU SAJA 'UNLOCKED'
                #    Tirai ini akan jalan animasinya selama 2.5 detik, lalu hilang (opacity 0)
                if st.session_state[kst] == "UNLOCKED":
                    st.markdown('<div class="magic-curtain-active"></div>', unsafe_allow_html=True)

                st.markdown(f'<div class="{marker_class}" style="display:none"></div>', unsafe_allow_html=True)

                cthumb, cinfo, cact = st.columns([0.8, 5, 0.5])
                with cthumb:
                    if dimg:
                        b64 = base64.b64encode(dimg).decode()
                        st.markdown(f"""<div style="width:60px; height:60px; border-radius:50%; overflow:hidden; border:2px solid rgba(157,78,221,0.5); margin:0 auto;"><img src="data:image/png;base64,{b64}" style="width:100%; height:100%; object-fit:cover;"></div>""", unsafe_allow_html=True)
                    else:
                        st.markdown("""<div style="width:60px; height:60px; border-radius:50%; border:1px solid rgba(255,255,255,0.1); display:flex; align-items:center; justify-content:center; color:#fff; margin:0 auto; background:rgba(255,255,255,0.05);">✨</div>""", unsafe_allow_html=True)
                with cinfo:
                    st.markdown(f"""<div style="padding-left:10px;"><span style="font-family:'Playfair Display'; font-weight:bold; font-size:1.2rem; color:#fff;">{dtitle}</span><br><span style="font-size:0.8rem; color:#aaa;">{dtime}</span></div>""", unsafe_allow_html=True)
                with cact:
                    if st.button("✕", key=f"btn_del_{did}_{dynamic_key}", type="secondary"):
                        st.session_state[del_mode] = True
                        st.session_state[ver_key] += 1
                        st.rerun()

                st.markdown("<hr style='border:0; border-top:1px solid rgba(255,255,255,0.1); margin:15px 0;'>", unsafe_allow_html=True)

                if st.session_state[del_mode]:
                    st.warning("⚠️ KONFIRMASI PENGHAPUSAN")
                    st.markdown("<small>Masukkan kunci (password) cerita ini untuk menghapus permanen.</small>", unsafe_allow_html=True)
                    del_pass_input = st.text_input("Kunci", type="password", key=f"input_del_{did}")
                    
                    col_d1, col_d2 = st.columns(2)
                    with col_d1:
                        if st.button("🔥 HAPUS", key=f"confirm_del_{did}", use_container_width=True):
                            if hash_password(del_pass_input) == dhash:
                                c.execute("DELETE FROM diary_entries WHERE id=?", (did,))
                                conn.commit()
                                st.toast("Terhapus selamanya.", icon="🗑️")
                                st.rerun()
                            else:
                                st.error("Kunci Salah!")
                    with col_d2:
                        if st.button("BATAL", key=f"cancel_del_{did}", type="secondary", use_container_width=True):
                            st.session_state[del_mode] = False
                            st.session_state[ver_key] += 1
                            st.rerun()

                else:
                    if st.session_state[kst] == "LOCKED" or st.session_state[kst] == "ANIMATING_OPEN":
                        # Tampilkan form password walau sedang 'ANIMATING_OPEN' (biar layout gak lompat)
                        # Tapi saat animating, ini akan tertutup div .magic-curtain-static
                        c1, c2 = st.columns([3, 1])
                        with c1:
                            inp = st.text_input("Pass", type="password", key=f"ip_{did}", placeholder="Masukkan kunci...", label_visibility="collapsed")
                        with c2:
                            if st.button("BUKA 🔓", key=f"op_{did}", use_container_width=True):
                                if hash_password(inp) == dhash:
                                    # KITA UBAH STATUS KE 'ANIMATING_OPEN' DULU
                                    st.session_state[kpm] = inp
                                    st.session_state[kst] = "ANIMATING_OPEN"
                                    st.session_state[ver_key] += 1
                                    st.rerun()
                                else:
                                    st.toast("Kunci salah.", icon="⛔")
                    
                    elif st.session_state[kst] == "UNLOCKED":
                        decrypted_text = vigenere_decrypt(dcontent, st.session_state[kpm])
                        ci, ct = st.columns([1, 1.5], gap="large")
                        with ci:
                            if dimg: st.image(dimg, use_container_width=True)
                            else: st.info("Tidak ada foto.")
                        with ct:
                            st.text_area("", value=decrypted_text, height=250, disabled=True, key=f"rd_{did}")
                            b1, b2 = st.columns(2)
                            with b1:
                                if st.button("EDIT", key=f"ed_{did}", use_container_width=True):
                                    st.session_state[kst] = "EDITING"
                                    st.session_state[ver_key] += 1
                                    st.rerun()
                            with b2:
                                if st.button("TUTUP", key=f"cl_{did}", type="secondary", use_container_width=True):
                                    time.sleep(0.6) 
                                    st.session_state[kst] = "LOCKED"
                                    del st.session_state[kpm]
                                    st.session_state[ver_key] += 1
                                    st.rerun()
                        
                    elif st.session_state[kst] == "EDITING":
                        curr_pass = st.session_state[kpm]
                        decrypted_text = vigenere_decrypt(dcontent, curr_pass)
                        et = st.text_input("Title", value=dtitle, key=f"et_{did}")
                        ec = st.text_area("Content", value=decrypted_text, height=300, key=f"ec_{did}")
                        b1, b2 = st.columns(2)
                        with b1:
                            if st.button("SIMPAN", key=f"sv_{did}", use_container_width=True):
                                enc_new = vigenere_encrypt(ec, curr_pass)
                                c.execute('UPDATE diary_entries SET title=?, encrypted_content=? WHERE id=?', (et, enc_new, did))
                                conn.commit()
                                st.session_state[kst] = "UNLOCKED"
                                st.session_state[ver_key] += 1
                                st.rerun()
                        with b2:
                            if st.button("BATAL", key=f"cn_{did}", type="secondary", use_container_width=True):
                                st.session_state[kst] = "UNLOCKED"
                                st.session_state[ver_key] += 1
                                st.rerun()
