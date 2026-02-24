import sys
import os
import base64

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from components.header import render_header
import streamlit as st

# Base64-encode tile images for inline HTML
def _load_b64(name):
    p = os.path.join(ROOT_DIR, "assets", "images", name)
    if os.path.isfile(p):
        with open(p, "rb") as f:
            return base64.b64encode(f.read()).decode("utf-8")
    return ""

_tile_images = (
    _load_b64("indusind.png"),
    _load_b64("yesbank.png"),
    _load_b64("overall.png"),
    _load_b64("campaign.png"),
)


st.set_page_config(
    page_title="Creditas Dashboard",
    layout="wide",
    page_icon=os.path.join(ROOT_DIR, "assets", "images", "logo", "favicon.ico"),
)

st.markdown(
    """
    <style>
        section[data-testid="stSidebar"] {
            display: none;
        }
        section[data-testid="stSidebar"] + div {
            margin-left: 0;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# Load CSS
with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# def load_css():
#     with open("assets/style.css") as f:
#         st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ================= HEADER =================
render_header()

# ================= NAV: query param -> page =================
module = st.query_params.get("module")
if isinstance(module, list):
    module = module[0] if module else None
route_map = {
    "ibl": "pages/1_IBL_Overview.py",
    "ybl": "pages/2_YBL_Overview.py",
    "overall": "pages/3_Overall.py",
    "campaign": "pages/4_Campaign_Stats.py",
}
if module in route_map:
    st.query_params.clear()
    st.switch_page(route_map[module])

# ================= TITLE + SUBTITLE (Creditas Dashboard / Centralized Analytics) =================
_hero_html = """
<div class="cd360-hero">
  <h1 class="cd360-hero-title">Creditas Dashboard</h1>
  <p class="cd360-hero-subtitle">Centralized Analytics &amp; Performance Monitoring</p>
</div>
"""
try:
    st.html(_hero_html)
except AttributeError:
    st.markdown(_hero_html, unsafe_allow_html=True)

# ================= SELECT A MODULE (light grey box + cards) =================
_select_module_html = """
<div class="cd360-section">
  <div class="cd360-section-title">Select a Module</div>
  <div class="cd360-tiles">
    <a class="cd360-card" href="?module=ibl">
      <div class="cd360-card-top">
        <span class="cd360-card-bank" style="color:#8b1d1d;">IndusInd Bank</span>
      </div>
      <div class="cd360-card-ill">
        <img class="cd360-card-tile-img" src="data:image/png;base64,%s" alt="IndusInd" />
        <svg viewBox="0 0 24 24" fill="none" stroke="#b91c1c" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">
          <path d="M7 10c1.5-3 5-4 7.5-2.5C16 8.5 16.5 10 16 12c-.5 2-2 3-4 3-2.5 0-4-1.5-5-3.5Z"/>
          <path d="M6 9c-1-1-2-1.5-3-1"/><path d="M18 9c1-1 2-1.5 3-1"/>
          <path d="M9 6c.5-1 1-2 2-2"/><path d="M15 6c-.5-1-1-2-2-2"/>
          <path d="M8 14c-1 1-1 3 0 4"/><path d="M16 14c1 1 1 3 0 4"/>
        </svg>
      </div>
      <div class="cd360-card-label">IBL Overview</div>
    </a>
    <a class="cd360-card" href="?module=ybl">
      <div class="cd360-card-top">
        <span class="cd360-card-bank" style="color:#1d4ed8;">✓ YES BANK</span>
      </div>
      <div class="cd360-card-ill">
        <img class="cd360-card-tile-img" src="data:image/png;base64,%s" alt="YES Bank" />
        <svg viewBox="0 0 24 24" fill="none" stroke="#db2777" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
          <path d="M20 6 9 17l-5-5"/><path d="M7 12l2 2"/>
        </svg>
      </div>
      <div class="cd360-card-label">YBL Overview</div>
    </a>
    <a class="cd360-card" href="?module=overall">
      <div class="cd360-card-top"><span class="cd360-card-bank">&nbsp;</span></div>
      <div class="cd360-card-ill">
        <img class="cd360-card-tile-img" src="data:image/png;base64,%s" alt="Overall" />
        <svg viewBox="0 0 24 24" fill="none" stroke="#3b82f6" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
          <path d="M4 19V5"/><path d="M4 19h16"/>
          <path d="M7 15v-4"/><path d="M11 15V8"/><path d="M15 15v-6"/><path d="M19 15v-9"/>
        </svg>
      </div>
      <div class="cd360-card-label">Overall Performance</div>
    </a>
    <a class="cd360-card" href="?module=campaign">
      <div class="cd360-card-top"><span class="cd360-card-bank">&nbsp;</span></div>
      <div class="cd360-card-ill">
        <img class="cd360-card-tile-img" src="data:image/png;base64,%s" alt="Campaign" />
        <svg viewBox="0 0 24 24" fill="none" stroke="#3b82f6" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
          <path d="M12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6Z"/>
          <path d="M19.4 15a7.8 7.8 0 0 0 .1-6"/><path d="M4.5 9a7.8 7.8 0 0 0 .1 6"/>
          <path d="M7 4.7A8.2 8.2 0 0 0 4.6 7"/><path d="M17 4.7A8.2 8.2 0 0 1 19.4 7"/>
          <path d="M7 19.3A8.2 8.2 0 0 1 4.6 17"/><path d="M17 19.3A8.2 8.2 0 0 0 19.4 17"/>
        </svg>
      </div>
      <div class="cd360-card-label">Campaign Stats</div>
    </a>
  </div>
</div>
"""
_select_module_html_rendered = _select_module_html % tuple(b64 or "" for b64 in _tile_images)
try:
    st.html(_select_module_html_rendered)
except AttributeError:
    st.markdown(_select_module_html_rendered, unsafe_allow_html=True)


