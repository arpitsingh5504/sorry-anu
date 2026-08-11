import os
import base64
import streamlit as st

# ============================================================
# 1. IMPORTS
# ============================================================

from pathlib import Path


# ============================================================
# 2. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="I'm Sorry — For Anu",
    page_icon="♡",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ============================================================
# 3. PERSONAL DETAILS
# ============================================================

HER_NAME = "Anu Srivastava"
HER_SHORT_NAME = "Anu"
MY_NAME = "Arpit Singh"

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"

MUSIC_FILE = ASSETS_DIR / "background.mp3"

MEMORY_IMAGES = [
    ASSETS_DIR / "memory1.jpg",
    ASSETS_DIR / "memory2.jpg",
    ASSETS_DIR / "memory3.jpg",
]


# ============================================================
# 4. HELPER FUNCTIONS
# ============================================================

def section_title(eyebrow, title, description=None):
    """Render a premium section heading."""
    html = f"""
    <div class="section-heading">
        <div class="eyebrow">{eyebrow}</div>
        <h2>{title}</h2>
        {f'<p>{description}</p>' if description else ''}
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)


def glass_card(number, title, text):
    """Render a glassmorphism reflection card."""
    st.markdown(
        f"""
        <div class="glass-card">
            <div class="card-number">{number}</div>
            <h3>{title}</h3>
            <p>{text}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def safe_image(path, caption="A memory"):
    """
    Display an image if it exists.
    Otherwise display an elegant placeholder.
    """
    if path.exists():
        encoded = base64.b64encode(path.read_bytes()).decode()
        extension = path.suffix.lower().replace(".", "")
        if extension == "jpg":
            extension = "jpeg"

        st.markdown(
            f"""
            <div class="memory-image-wrapper">
                <img
                    src="data:image/{extension};base64,{encoded}"
                    alt="{caption}"
                    class="memory-image"
                />
                <div class="image-overlay">
                    <span>{caption}</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"""
            <div class="memory-placeholder">
                <div class="placeholder-icon">♡</div>
                <div>{caption}</div>
                <small>Place your photo in assets/ to reveal this memory.</small>
            </div>
            """,
            unsafe_allow_html=True,
        )


def divider():
    st.markdown('<div class="cinematic-divider"></div>', unsafe_allow_html=True)


def render_quote(text, author=None):
    author_html = f'<span class="quote-author">— {author}</span>' if author else ""
    st.markdown(
        f"""
        <div class="cinematic-quote">
            <span class="quote-mark">“</span>
            <p>{text}</p>
            {author_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_memory(index, title, text, image_path):
    st.markdown(
        f"""
        <div class="memory-text">
            <span class="timeline-number">0{index}</span>
            <h3>{title}</h3>
            <p>{text}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    safe_image(image_path, title)


# ============================================================
# 5. CSS
# ============================================================

st.markdown(
    """
<style>

@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@300;400;500;600;700&family=Inter:wght@300;400;500;600&family=Montserrat:wght@300;400;500;600&display=swap');

:root {
    --black: #050505;
    --black-soft: #090909;
    --wine: #2b1018;
    --burgundy: #491b29;
    --rose: #b8838d;
    --rose-light: #d6a9b0;
    --white: #f4f0ee;
    --muted: #a49b9c;
    --line: rgba(255,255,255,0.10);
    --glass: rgba(255,255,255,0.045);
}

/* ----------------------------------------------------------
   GLOBAL
---------------------------------------------------------- */

html {
    scroll-behavior: smooth;
}

body {
    background: var(--black);
}

.stApp {
    background:
        radial-gradient(
            circle at 50% -10%,
            rgba(92, 29, 47, 0.25),
            transparent 35%
        ),
        linear-gradient(
            180deg,
            #030303 0%,
            #070506 35%,
            #050505 100%
        );
    color: var(--white);
}

#MainMenu,
header,
footer,
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"] {
    display: none !important;
}

.block-container {
    padding: 0 !important;
    max-width: 100% !important;
}

section[data-testid="stSidebar"] {
    display: none;
}

* {
    box-sizing: border-box;
}

p {
    font-family: 'Inter', sans-serif;
}

/* ----------------------------------------------------------
   GRAIN / ATMOSPHERE
---------------------------------------------------------- */

.stApp::before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 1000;
    opacity: 0.035;
    background-image:
        url("data:image/svg+xml,%3Csvg viewBox='0 0 180 180' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='.5'/%3E%3C/svg%3E");
}

.stApp::after {
    content: "";
    position: fixed;
    width: 600px;
    height: 600px;
    border-radius: 50%;
    background: rgba(117, 34, 57, 0.06);
    filter: blur(100px);
    top: 20%;
    left: 50%;
    transform: translateX(-50%);
    pointer-events: none;
    z-index: 0;
}

/* ----------------------------------------------------------
   HERO
---------------------------------------------------------- */

.hero {
    min-height: 100vh;
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    overflow: hidden;
    padding: 80px 24px;
    background:
        radial-gradient(
            circle at 50% 42%,
            rgba(105, 36, 56, 0.24),
            transparent 34%
        ),
        linear-gradient(
            180deg,
            rgba(0,0,0,.2),
            rgba(0,0,0,.8)
        );
}

.hero::before {
    content: "";
    position: absolute;
    width: 520px;
    height: 520px;
    border: 1px solid rgba(194, 128, 143, 0.10);
    border-radius: 50%;
    animation: pulseRing 7s ease-in-out infinite;
}

.hero::after {
    content: "";
    position: absolute;
    width: 340px;
    height: 340px;
    border: 1px solid rgba(194, 128, 143, 0.08);
    border-radius: 50%;
    animation: pulseRing 7s ease-in-out infinite 1s;
}

.hero-content {
    position: relative;
    z-index: 3;
    max-width: 1000px;
}

.hero-eyebrow {
    font-family: 'Montserrat', sans-serif;
    font-size: 11px;
    letter-spacing: 6px;
    text-transform: uppercase;
    color: var(--rose-light);
    margin-bottom: 26px;
    animation: fadeUp 1.5s ease both;
}

.hero h1 {
    margin: 0;
    font-family: 'Cormorant Garamond', serif;
    font-size: clamp(65px, 11vw, 150px);
    font-weight: 300;
    line-height: .82;
    letter-spacing: -5px;
    color: #f7f1ef;
    animation: fadeUp 1.8s ease .2s both;
}

.hero-subtitle {
    margin: 35px auto 0;
    max-width: 680px;
    color: #c8c0c0;
    font-family: 'Cormorant Garamond', serif;
    font-size: clamp(21px, 2.5vw, 30px);
    line-height: 1.4;
    font-style: italic;
    animation: fadeUp 1.8s ease .5s both;
}

.hero-button {
    display: inline-block;
    margin-top: 48px;
    padding: 15px 28px;
    border: 1px solid rgba(211, 161, 173, .4);
    color: var(--white);
    text-decoration: none;
    font-family: 'Montserrat', sans-serif;
    font-size: 11px;
    letter-spacing: 3px;
    text-transform: uppercase;
    transition: all .4s ease;
    animation: fadeUp 1.8s ease .8s both;
    background: rgba(255,255,255,.025);
    backdrop-filter: blur(15px);
}

.hero-button:hover {
    background: rgba(150, 64, 85, .18);
    border-color: rgba(211, 161, 173, .75);
    transform: translateY(-3px);
}

.scroll-indicator {
    position: absolute;
    bottom: 35px;
    left: 50%;
    transform: translateX(-50%);
    color: rgba(255,255,255,.35);
    font-family: 'Montserrat', sans-serif;
    font-size: 9px;
    letter-spacing: 4px;
    text-transform: uppercase;
    animation: breathe 2.5s ease-in-out infinite;
}

/* ----------------------------------------------------------
   PARTICLES
---------------------------------------------------------- */

.particle {
    position: absolute;
    width: 3px;
    height: 3px;
    background: rgba(220, 170, 180, .45);
    border-radius: 50%;
    animation: floatParticle 8s linear infinite;
}

.p1 { left: 12%; top: 75%; animation-delay: 0s; }
.p2 { left: 23%; top: 30%; animation-delay: 2s; }
.p3 { left: 78%; top: 70%; animation-delay: 4s; }
.p4 { left: 88%; top: 25%; animation-delay: 1s; }
.p5 { left: 65%; top: 45%; animation-delay: 5s; }
.p6 { left: 35%; top: 65%; animation-delay: 3s; }

/* ----------------------------------------------------------
   SECTIONS
---------------------------------------------------------- */

.section {
    position: relative;
    z-index: 2;
    max-width: 1150px;
    margin: auto;
    padding: 130px 35px;
}

.section-dark {
    max-width: none;
    padding: 150px 35px;
    background:
        linear-gradient(
            180deg,
            rgba(0,0,0,0),
            rgba(40,12,21,.22),
            rgba(0,0,0,0)
        );
}

.section-inner {
    max-width: 1150px;
    margin: auto;
}

.section-heading {
    text-align: center;
    max-width: 850px;
    margin: 0 auto 80px;
}

.eyebrow {
    color: var(--rose-light);
    font-family: 'Montserrat', sans-serif;
    text-transform: uppercase;
    font-size: 10px;
    letter-spacing: 5px;
    margin-bottom: 20px;
}

.section-heading h2 {
    font-family: 'Cormorant Garamond', serif;
    font-weight: 400;
    font-size: clamp(48px, 6vw, 82px);
    line-height: .95;
    margin: 0;
    color: #f4efed;
    letter-spacing: -2px;
}

.section-heading p {
    color: #999192;
    max-width: 620px;
    margin: 25px auto 0;
    font-size: 14px;
    line-height: 1.9;
    font-weight: 300;
}

/* ----------------------------------------------------------
   INTRO
---------------------------------------------------------- */

.intro-card {
    max-width: 850px;
    margin: auto;
    padding: 75px 70px;
    border: 1px solid var(--line);
    background:
        linear-gradient(
            135deg,
            rgba(255,255,255,.055),
            rgba(255,255,255,.015)
        );
    backdrop-filter: blur(25px);
    box-shadow: 0 40px 100px rgba(0,0,0,.4);
    position: relative;
}

.intro-card::before {
    content: "";
    position: absolute;
    top: 0;
    left: 50%;
    width: 80px;
    height: 1px;
    transform: translateX(-50%);
    background: var(--rose-light);
}

.intro-card p {
    font-family: 'Cormorant Garamond', serif;
    color: #d5cecd;
    font-size: 27px;
    line-height: 1.65;
    text-align: center;
    margin: 0 0 20px;
}

.intro-signature {
    text-align: center;
    margin-top: 35px;
    color: var(--rose-light);
    font-family: 'Cormorant Garamond', serif;
    font-size: 22px;
    font-style: italic;
}

/* ----------------------------------------------------------
   APOLOGY
---------------------------------------------------------- */

.apology-container {
    max-width: 900px;
    margin: auto;
}

.apology-lead {
    font-family: 'Cormorant Garamond', serif;
    font-size: clamp(32px, 4vw, 52px);
    color: #eee6e5;
    line-height: 1.25;
    text-align: center;
    margin-bottom: 50px;
}

.apology-body {
    color: #aaa1a1;
    font-size: 15px;
    line-height: 2.15;
    text-align: center;
    font-weight: 300;
}

.highlight {
    color: #e2c9ce;
}

/* ----------------------------------------------------------
   GLASS CARDS
---------------------------------------------------------- */

.cards-row {
    margin-bottom: 25px;
}

.glass-card {
    min-height: 285px;
    padding: 35px;
    border: 1px solid rgba(255,255,255,.08);
    background:
        linear-gradient(
            145deg,
            rgba(255,255,255,.055),
            rgba(255,255,255,.015)
        );
    backdrop-filter: blur(18px);
    transition: transform .45s ease, border-color .45s ease, box-shadow .45s ease;
    position: relative;
    overflow: hidden;
}

.glass-card::after {
    content: "";
    position: absolute;
    width: 130px;
    height: 130px;
    right: -65px;
    top: -65px;
    border-radius: 50%;
    background: rgba(132, 46, 69, .15);
    filter: blur(35px);
}

.glass-card:hover {
    transform: translateY(-8px);
    border-color: rgba(201, 143, 155, .28);
    box-shadow: 0 25px 60px rgba(0,0,0,.3);
}

.card-number {
    color: rgba(211,161,173,.6);
    font-family: 'Montserrat', sans-serif;
    font-size: 10px;
    letter-spacing: 3px;
    margin-bottom: 55px;
}

.glass-card h3 {
    color: #e9e2e0;
    font-family: 'Cormorant Garamond', serif;
    font-size: 27px;
    font-weight: 500;
    margin: 0 0 15px;
}

.glass-card p {
    color: #989091;
    font-size: 13px;
    line-height: 1.8;
    font-weight: 300;
}

/* ----------------------------------------------------------
   DIVIDER
---------------------------------------------------------- */

.cinematic-divider {
    width: 1px;
    height: 100px;
    margin: 20px auto;
    background: linear-gradient(
        to bottom,
        transparent,
        rgba(197,137,151,.5),
        transparent
    );
}

/* ----------------------------------------------------------
   MEMORIES
---------------------------------------------------------- */

.memory-block {
    margin-bottom: 100px;
}

.memory-text {
    padding: 20px 15px 35px;
}

.timeline-number {
    font-family: 'Montserrat', sans-serif;
    color: var(--rose-light);
    font-size: 10px;
    letter-spacing: 4px;
}

.memory-text h3 {
    font-family: 'Cormorant Garamond', serif;
    font-size: 40px;
    font-weight: 400;
    margin: 15px 0;
    color: #eee8e6;
}

.memory-text p {
    max-width: 500px;
    color: #969091;
    font-size: 14px;
    line-height: 2;
}

.memory-image-wrapper {
    position: relative;
    width: 100%;
    height: 360px;
    overflow: hidden;
    border: 1px solid rgba(255,255,255,.08);
    background: #0d0a0b;
}

.memory-image {
    width: 100%;
    height: 100%;
    object-fit: cover;
    filter: grayscale(20%) contrast(105%);
    transition: transform 1s ease, filter 1s ease;
}

.memory-image-wrapper:hover .memory-image {
    transform: scale(1.06);
    filter: grayscale(0%) contrast(105%);
}

.image-overlay {
    position: absolute;
    inset: auto 0 0 0;
    padding: 40px 25px 20px;
    background: linear-gradient(transparent, rgba(0,0,0,.85));
    color: #ddd;
    font-family: 'Cormorant Garamond', serif;
    font-size: 20px;
}

.memory-placeholder {
    height: 360px;
    border: 1px dashed rgba(255,255,255,.12);
    display: flex;
    align-items: center;
    justify-content: center;
    flex-direction: column;
    background:
        radial-gradient(
            circle,
            rgba(98,30,48,.18),
            transparent 60%
        );
    color: #777071;
    font-family: 'Cormorant Garamond', serif;
    font-size: 22px;
}

.memory-placeholder small {
    font-family: 'Inter', sans-serif;
    font-size: 10px;
    color: #555;
    margin-top: 10px;
}

.placeholder-icon {
    color: rgba(202,143,157,.35);
    font-size: 35px;
    margin-bottom: 10px;
}

/* ----------------------------------------------------------
   MEANS TO ME
---------------------------------------------------------- */

.meaning-section {
    min-height: 90vh;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    position: relative;
    overflow: hidden;
    padding: 120px 25px;
}

.meaning-section::before {
    content: "";
    position: absolute;
    width: 600px;
    height: 600px;
    background: rgba(75,20,35,.20);
    border-radius: 50%;
    filter: blur(120px);
}

.meaning-content {
    position: relative;
    max-width: 900px;
    z-index: 2;
}

.meaning-small {
    color: #9e9595;
    font-family: 'Cormorant Garamond', serif;
    font-size: 28px;
    line-height: 1.7;
    margin: 12px 0;
}

.meaning-main {
    color: #eee7e5;
    font-family: 'Cormorant Garamond', serif;
    font-size: clamp(45px, 7vw, 90px);
    font-weight: 300;
    line-height: .95;
    margin: 55px 0;
}

/* ----------------------------------------------------------
   NO EXCUSES
---------------------------------------------------------- */

.no-excuses {
    max-width: 850px;
    margin: auto;
    text-align: center;
    padding: 90px 40px;
    border-top: 1px solid rgba(255,255,255,.07);
    border-bottom: 1px solid rgba(255,255,255,.07);
}

.no-excuses h2 {
    font-family: 'Cormorant Garamond', serif;
    font-size: clamp(55px, 7vw, 100px);
    font-weight: 300;
    color: #e8dfdd;
    margin: 0 0 50px;
}

.no-excuses p {
    color: #aaa0a0;
    font-family: 'Cormorant Garamond', serif;
    font-size: 26px;
    line-height: 1.65;
    margin: 10px 0;
}

/* ----------------------------------------------------------
   LETTER
---------------------------------------------------------- */

.letter-wrapper {
    max-width: 850px;
    margin: auto;
}

.letter {
    position: relative;
    padding: 80px 75px;
    background:
        linear-gradient(
            135deg,
            rgba(255,255,255,.07),
            rgba(255,255,255,.025)
        );
    border: 1px solid rgba(211,161,173,.18);
    box-shadow:
        0 50px 120px rgba(0,0,0,.55),
        inset 0 0 80px rgba(91,29,45,.07);
    backdrop-filter: blur(30px);
}

.letter::before {
    content: "“";
    position: absolute;
    top: -30px;
    left: 35px;
    font-family: 'Cormorant Garamond', serif;
    font-size: 140px;
    color: rgba(190,125,140,.12);
}

.letter-date {
    text-align: right;
    color: #756d6e;
    font-family: 'Montserrat', sans-serif;
    font-size: 9px;
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-bottom: 50px;
}

.letter h3 {
    font-family: 'Cormorant Garamond', serif;
    font-size: 35px;
    font-weight: 400;
    color: #e9e1df;
    margin-bottom: 35px;
}

.letter p {
    font-family: 'Cormorant Garamond', serif;
    font-size: 22px;
    line-height: 1.8;
    color: #c0b8b7;
    margin: 0 0 24px;
}

.letter .signature {
    margin-top: 55px;
    font-family: 'Cormorant Garamond', serif;
    font-size: 30px;
    font-style: italic;
    color: #dfc1c8;
}

/* ----------------------------------------------------------
   RESPECT SECTION
---------------------------------------------------------- */

.respect {
    min-height: 80vh;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 130px 30px;
    background:
        radial-gradient(
            circle at center,
            rgba(77,24,40,.22),
            transparent 55%
        );
}

.respect-inner {
    max-width: 900px;
}

.respect h2 {
    font-family: 'Cormorant Garamond', serif;
    font-weight: 300;
    font-size: clamp(52px, 7vw, 95px);
    line-height: .95;
    margin: 0 0 55px;
}

.respect p {
    font-family: 'Cormorant Garamond', serif;
    color: #aaa1a1;
    font-size: 27px;
    line-height: 1.7;
}

/* ----------------------------------------------------------
   FINAL
---------------------------------------------------------- */

.final-section {
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 100px 25px;
    background:
        radial-gradient(
            ellipse at center,
            rgba(68,19,34,.20),
            transparent 55%
        ),
        #020202;
}

.final-inner {
    max-width: 1000px;
}

.final-line {
    color: #817879;
    font-family: 'Cormorant Garamond', serif;
    font-size: clamp(25px, 3vw, 38px);
    line-height: 1.5;
    margin: 12px 0;
    animation: fadeUp 1.4s ease both;
}

.final-main {
    font-family: 'Cormorant Garamond', serif;
    color: #eee5e3;
    font-size: clamp(65px, 10vw, 145px);
    font-weight: 300;
    line-height: .82;
    margin: 55px 0;
    letter-spacing: -4px;
}

.final-apology {
    font-family: 'Cormorant Garamond', serif;
    color: #e7d3d7;
    font-size: clamp(60px, 9vw, 125px);
    font-weight: 400;
    margin: 65px 0 25px;
    text-shadow:
        0 0 40px rgba(177,96,119,.20);
}

.final-heart {
    color: #c78696;
    font-size: 30px;
    animation: heartGlow 2.5s ease-in-out infinite;
}

.signature-final {
    font-family: 'Cormorant Garamond', serif;
    font-style: italic;
    font-size: 23px;
    color: #847b7c;
    margin-top: 20px;
}

/* ----------------------------------------------------------
   INTERACTION
---------------------------------------------------------- */

.interaction {
    max-width: 850px;
    margin: auto;
    text-align: center;
    padding: 80px 30px 120px;
}

.interaction h3 {
    font-family: 'Cormorant Garamond', serif;
    font-size: 45px;
    font-weight: 400;
    color: #e8dfdd;
}

.interaction p {
    color: #858080;
    font-size: 13px;
    line-height: 1.8;
    max-width: 550px;
    margin: 15px auto 35px;
}

div.stButton > button {
    width: 100%;
    min-height: 52px;
    border-radius: 0;
    border: 1px solid rgba(205,150,164,.35);
    background: rgba(255,255,255,.025);
    color: #e7dfe0;
    font-family: 'Montserrat', sans-serif;
    font-size: 10px;
    letter-spacing: 2px;
    text-transform: uppercase;
    transition: all .35s ease;
}

div.stButton > button:hover {
    border-color: rgba(205,150,164,.75);
    background: rgba(115,38,57,.18);
    color: white;
    transform: translateY(-3px);
    box-shadow: 0 15px 35px rgba(0,0,0,.3);
}

.response-box {
    margin: 35px auto 0;
    max-width: 650px;
    padding: 30px;
    border: 1px solid rgba(202,143,157,.20);
    background: rgba(255,255,255,.035);
    color: #c6bdbd;
    font-family: 'Cormorant Garamond', serif;
    font-size: 25px;
    line-height: 1.5;
}

/* ----------------------------------------------------------
   MUSIC
---------------------------------------------------------- */

.music-box {
    max-width: 600px;
    margin: 0 auto 50px;
    padding: 25px;
    text-align: center;
    border: 1px solid rgba(255,255,255,.07);
    background: rgba(255,255,255,.025);
}

.music-label {
    color: #817879;
    font-family: 'Montserrat', sans-serif;
    text-transform: uppercase;
    font-size: 9px;
    letter-spacing: 4px;
    margin-bottom: 15px;
}

/* ----------------------------------------------------------
   FOOTER
---------------------------------------------------------- */

.footer {
    padding: 70px 25px;
    border-top: 1px solid rgba(255,255,255,.06);
    text-align: center;
    background: #020202;
}

.footer p {
    color: #555052;
    font-family: 'Cormorant Garamond', serif;
    font-size: 17px;
    margin: 7px;
}

.footer-name {
    color: #8c6b73;
}

/* ----------------------------------------------------------
   ANIMATIONS
---------------------------------------------------------- */

@keyframes fadeUp {
    from {
        opacity: 0;
        transform: translateY(35px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes breathe {
    0%, 100% {
        opacity: .25;
        transform: translate(-50%, 0);
    }
    50% {
        opacity: .7;
        transform: translate(-50%, -7px);
    }
}

@keyframes pulseRing {
    0%, 100% {
        transform: scale(.95);
        opacity: .25;
    }
    50% {
        transform: scale(1.04);
        opacity: .6;
    }
}

@keyframes floatParticle {
    0% {
        transform: translateY(0);
        opacity: 0;
    }
    20% {
        opacity: .6;
    }
    80% {
        opacity: .6;
    }
    100% {
        transform: translateY(-180px);
        opacity: 0;
    }
}

@keyframes heartGlow {
    0%, 100% {
        opacity: .45;
        text-shadow: 0 0 10px rgba(199,134,150,.1);
        transform: scale(1);
    }
    50% {
        opacity: 1;
        text-shadow: 0 0 35px rgba(199,134,150,.5);
        transform: scale(1.08);
    }
}

/* ----------------------------------------------------------
   MOBILE
---------------------------------------------------------- */

@media (max-width: 768px) {

    .hero {
        min-height: 92vh;
        padding: 50px 20px;
    }

    .hero h1 {
        font-size: 72px;
        letter-spacing: -3px;
    }

    .hero::before {
        width: 330px;
        height: 330px;
    }

    .hero::after {
        width: 220px;
        height: 220px;
    }

    .section {
        padding: 90px 20px;
    }

    .section-dark {
        padding: 100px 20px;
    }

    .section-heading {
        margin-bottom: 55px;
    }

    .section-heading h2 {
        font-size: 53px;
    }

    .intro-card {
        padding: 45px 25px;
    }

    .intro-card p {
        font-size: 23px;
    }

    .glass-card {
        min-height: auto;
        margin-bottom: 18px;
        padding: 30px;
    }

    .card-number {
        margin-bottom: 35px;
    }

    .memory-image-wrapper,
    .memory-placeholder {
        height: 280px;
    }

    .memory-text h3 {
        font-size: 35px;
    }

    .meaning-section {
        min-height: 80vh;
        padding: 100px 20px;
    }

    .meaning-small {
        font-size: 22px;
    }

    .meaning-main {
        font-size: 56px;
    }

    .no-excuses {
        padding: 60px 20px;
    }

    .no-excuses p {
        font-size: 22px;
    }

    .letter {
        padding: 55px 27px;
    }

    .letter p {
        font-size: 20px;
        line-height: 1.7;
    }

    .letter h3 {
        font-size: 31px;
    }

    .respect {
        padding: 100px 20px;
    }

    .respect p {
        font-size: 23px;
    }

    .final-main {
        font-size: 67px;
        letter-spacing: -2px;
    }

    .final-apology {
        font-size: 66px;
    }

    .interaction {
        padding: 60px 20px 100px;
    }
}

</style>
""",
    unsafe_allow_html=True,
)


# ============================================================
# 6. JAVASCRIPT / INTERACTION SUPPORT
# ============================================================
#
# Streamlit intentionally isolates custom JavaScript embedded
# inside markdown. Therefore the main experience uses CSS
# animation + Streamlit interaction for reliability.
#
# Smooth scrolling is enabled globally through:
# html { scroll-behavior: smooth; }
#
# ============================================================


# ============================================================
# 7. HERO SECTION
# ============================================================

st.markdown(
f"""<section class="hero" id="top">

<div class="particle p1"></div>
<div class="particle p2"></div>
<div class="particle p3"></div>
<div class="particle p4"></div>
<div class="particle p5"></div>
<div class="particle p6"></div>

<div class="hero-content">

<div class="hero-eyebrow">
A letter I should have written sooner
</div>

<h1>
For {HER_SHORT_NAME}…
</h1>

<div class="hero-subtitle">
The girl I never wanted to hurt.
</div>

<div class="final-apology"
style="font-size:clamp(60px,8vw,105px); margin:50px 0 0;">
I'm Sorry.
</div>

<div class="hero-subtitle"
style="font-size:19px; max-width:620px;">
Anu, I know an apology cannot undo what happened.
But there are things I still need to say.
</div>

<a href="#introduction" class="hero-button">
Read What I Couldn't Say →
</a>

</div>

<div class="scroll-indicator">
↓ &nbsp; slowly
</div>

</section>""",
unsafe_allow_html=True,
)


# ============================================================
# 8. INTRODUCTION
# ============================================================

st.markdown('<div id="introduction"></div>', unsafe_allow_html=True)

st.markdown(
f"""<section class="section">

<div class="section-heading">

<div class="eyebrow">
From Arpit, to Anu
</div>

<h2>
Some things are difficult
to say out loud.
</h2>

</div>

<div class="intro-card">

<p>
There are some things that are difficult to say out loud.
</p>

<p>
So I built this little corner of the internet
just to say them properly.
</p>

<div class="intro-signature">
— {MY_NAME}
</div>

</div>

</section>""",
unsafe_allow_html=True,
)


# ============================================================
# OPTIONAL MUSIC
# ============================================================

if MUSIC_FILE.exists():

    st.markdown(
        """
        <div class="music-box">
            <div class="music-label">
                A little music while you read
            </div>
        """,
        unsafe_allow_html=True,
    )

    st.audio(str(MUSIC_FILE))

    st.markdown("</div>", unsafe_allow_html=True)


# ============================================================
# 9. APOLOGY
# ============================================================

st.markdown('<div id="apology"></div>', unsafe_allow_html=True)

st.markdown(
f"""<section class="section section-dark">

<div class="section-heading">

<div class="eyebrow">
The part I owe you
</div>

<h2>
Anu, I owe you a real apology.
</h2>

</div>

<div class="apology-container">

<div class="apology-lead">
I know I hurt you.
And I know that simply saying “sorry”
doesn't make that hurt disappear.
</div>

<div class="apology-body">

<p>
I understand why you're angry.
I understand why you're disappointed.
And honestly, I don't blame you for feeling the way you do.
</p>

<p>
There are things I could explain.
There are things I could try to justify.
But I don't want to turn my apology into a list of excuses.
</p>

<p>
I should have listened better.
I should have understood you better.
I should have paid attention to the things
that were hurting you instead of realizing them too late.
</p>

<p>
<span class="highlight">
I take responsibility for the part I played in hurting you.
</span>
</p>

<p>
I'm not asking you to forget.
I'm not asking you to suddenly stop being angry.
And I'm definitely not asking you to make a decision
just because I created this.
</p>

<p>
I just wanted, at least once,
to say sorry without defending myself.
</p>

</div>

</div>

</section>""",
unsafe_allow_html=True,
)


# ============================================================
# 10. WHAT I REALIZED
# ============================================================

st.markdown('<div id="realized"></div>', unsafe_allow_html=True)

section_title(
    "Things I understand now",
    "What I realized.",
    "Some lessons become painfully clear only after we have already caused the hurt."
)

cards = [
    (
        "01",
        "I should have listened to you.",
        "Sometimes I heard your words without really hearing what was underneath them. I understand now that listening isn't just waiting for my turn to speak."
    ),
    (
        "02",
        "I should have understood your feelings.",
        "Your feelings didn't need to be convenient for me to be valid. I should have tried harder to understand your perspective instead of looking only at mine."
    ),
    (
        "03",
        "I should have valued the little things.",
        "The ordinary moments were never ordinary. The conversations, jokes, calls and small pieces of everyday life were things I should have appreciated while I had them."
    ),
    (
        "04",
        "I should have handled things differently.",
        "There were moments where patience, honesty and maturity would have changed everything. I wish I had chosen those things sooner."
    ),
    (
        "05",
        "I should have protected what mattered to me.",
        "Having someone important in your life is not enough. You have to treat their trust, feelings and presence with care. I understand that much more clearly now."
    ),
]

for start in range(0, len(cards), 2):

    row = cards[start:start + 2]

    columns = st.columns(len(row), gap="large")

    for column, card in zip(columns, row):

        with column:
            glass_card(card[0], card[1], card[2])





# ============================================================
# 12. WHAT Anu MEANS TO ME
# ============================================================

st.markdown('<div id="meaning"></div>', unsafe_allow_html=True)

st.markdown(
"""<section class="meaning-section">

<div class="meaning-content">

<div class="eyebrow">
What you meant to me
</div>

<div class="meaning-small">
Anu, you were never just a relationship to me.
</div>

<div class="meaning-small">
You became part of my everyday life.
</div>

<div class="meaning-small">
Someone I looked forward to talking to.
</div>

<div class="meaning-small">
Someone whose happiness mattered to me.
</div>

<div class="meaning-small">
Someone whose presence became familiar.
</div>

<div class="meaning-main">
And I should have treated
that presence with more care.
</div>

</div>

</section>""",
unsafe_allow_html=True,
)


# ============================================================
# 13. NO EXCUSES
# ============================================================

st.markdown('<div id="no-excuses"></div>', unsafe_allow_html=True)

st.markdown(
"""<section class="section">

<div class="no-excuses">

<div class="eyebrow">
Accountability
</div>

<h2>No excuses.</h2>

<p>
I could explain why I did what I did.
</p>

<p>
But an explanation doesn't erase the hurt.
</p>

<p>
So I'm not here to defend myself.
</p>

<p>
I'm here to acknowledge it.
</p>

</div>

</section>""",
unsafe_allow_html=True,
)


# ============================================================
# 14. PERSONAL LETTER
# ============================================================

st.markdown('<div id="letter"></div>', unsafe_allow_html=True)

section_title(
    "The words that matter most",
    "A letter from Appy to Anu",
)

st.markdown(
f"""<div class="letter-wrapper">
<div class="letter">

<div class="letter-date">
Written with honesty
</div>

<h3>Dear Hunny Bunny,</h3>

<p>
I don't really know where to begin, because when someone
has been hurt by you, there is no perfect opening line
that suddenly makes everything okay.
</p>

<p>
So I'll start with the simplest thing I can say:
I'm sorry.
</p>

<p>
I'm sorry for the things I did, the things I didn't do,
the moments where I should have listened, and the moments
where I should have understood you better.
</p>

<p>
I know you have every right to be angry with me.
I know that trust and feelings don't come with an
automatic reset button just because someone says sorry.
</p>

<p>
And I don't want this letter to become an excuse.
I don't want to explain away your hurt or tell you
that you should look at things differently.
</p>

<p>
Your feelings are yours, and I respect them.
</p>

<p>
What hurts me most is knowing that someone who once
felt comfortable, familiar and important around me
ended up feeling hurt because of me.
</p>

<p>
I think about the ordinary memories more than anything.
The random conversations. The silly moments.
The things that probably seemed insignificant at the time.
Somehow, those are the things that stay.
</p>

<p>
Thank you for every moment you gave me.
Thank you for the patience you had.
Thank you for the happiness, conversations,
memories and experiences that became part of my life.
</p>

<p>
I'm not writing this because I expect something from you.
I'm not asking you to come back.
I'm not asking you to forget what happened.
And I'm not asking you to forgive me before you're ready.
</p>

<p>
If you need distance, I respect that.
If you need time, I respect that.
If your decision is that you don't want this relationship
anymore, I will respect that too.
</p>

<p>
I just wanted you to know that behind this apology
is someone who genuinely regrets hurting you
and who finally understands that love isn't only
about wanting someone in your life.
</p>

<p>
It's also about making them feel heard,
respected, safe and valued.
</p>

<p>
I should have understood that sooner.
</p>

<p>
I'm sorry, Hunny Bunny.
Truly.
</p>

<div class="signature">
— Appy Puppy
</div>

</div>
</div>""",
unsafe_allow_html=True,
)


# ============================================================
# 15. RESPECT SECTION
# ============================================================

st.markdown('<div id="respect"></div>', unsafe_allow_html=True)

st.markdown(
"""<section class="respect">

<div class="respect-inner">

<div class="eyebrow">
No pressure. Just respect.
</div>

<h2>
If you decide<br>
not to come back…
</h2>

<p>
I will respect that, Anu.
</p>

<p>
I won't try to force myself back into your life.
</p>

<p>
I won't make you feel guilty for choosing yourself.
</p>

<p>
I'll always be grateful for what we shared.
</p>

<p>
And I'll genuinely wish happiness for you.
</p>

<div class="meaning-main"
style="font-size:clamp(42px,6vw,75px); margin-top:70px;">
Because loving someone
also means respecting
their choice.
</div>

</div>

</section>""",
unsafe_allow_html=True,
)


# ============================================================
# 16. FINAL CINEMATIC MESSAGE
# ============================================================

st.markdown('<div id="final"></div>', unsafe_allow_html=True)

st.markdown(
"""<section class="final-section">

<div class="final-inner">

<div class="eyebrow">
Before you leave
</div>

<div class="final-line">
I don't know what happens next.
</div>

<div style="height:25px"></div>

<div class="final-line">
Maybe someday you forgive me.
</div>

<div class="final-line">
Maybe you don't.
</div>

<div class="final-line">
Maybe we talk again.
</div>

<div class="final-line">
Maybe we don't.
</div>

<div class="final-main">
Whatever<br>
happens…
</div>

<div class="final-line" style="color:#b7aeae;">
Thank you for being a part of my life, Anu.
</div>

<div class="final-apology">
I'm Sorry.
</div>

<div class="final-heart">
♥
</div>

<div class="signature-final">
— Arpit Singh
</div>

</div>

</section>""",
unsafe_allow_html=True,
)


# ============================================================
# 17. INTERACTIVE BUTTONS
# ============================================================

st.markdown(
"""<div class="interaction">

<div class="eyebrow">
Only if you want to
</div>

<h3>
You don't owe me an answer.
</h3>

<p>
These aren't choices I'm asking you to make.
They're simply here if, someday, you feel like leaving
a little message behind.
</p>

</div>""",
unsafe_allow_html=True,
)


if "response" not in st.session_state:
    st.session_state.response = None


col1, col2 = st.columns(2, gap="large")

with col1:
    forgive = st.button(
        "I Forgive You  ♥",
        key="forgive_button",
        use_container_width=True,
    )

with col2:
    need_time = st.button(
        "I Need Time",
        key="time_button",
        use_container_width=True,
    )


if forgive:
    st.session_state.response = "forgive"

if need_time:
    st.session_state.response = "time"


if st.session_state.response == "forgive":

    st.markdown(
"""<div class="response-box">
Thank you, Anu.<br><br>
I won't take that forgiveness lightly.
Whatever happens from here, I'll always be grateful
that you chose to give me that grace.
</div>""",
unsafe_allow_html=True,
    )

elif st.session_state.response == "time":

    st.markdown(
"""<div class="response-box">
Take all the time you need, Anu.<br><br>
I respect your space.
You don't have to rush your feelings,
your decision, or anything else.
</div>""",
unsafe_allow_html=True,
    )


# ============================================================
# 18. FOOTER
# ============================================================

st.markdown(
f"""<div class="footer">

<p>
Made quietly, honestly and with care.
</p>

<p class="footer-name">
{MY_NAME} → Anushka Srivastava
</p>

<p style="font-size:13px; margin-top:25px;">
Some apologies aren't meant to change someone's decision.
Sometimes they're simply meant to finally be sincere.
</p>

</div>""",
unsafe_allow_html=True,
)