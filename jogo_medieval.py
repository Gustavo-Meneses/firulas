import streamlit as st
import streamlit.components.v1 as components
import random
import time
from core.storage import init_db, save_run, get_ranking, get_global_stats

# ============================================================
# CONFIGURAÇÃO DA PÁGINA & INICIALIZAÇÃO DO STORAGE (core/)
# ============================================================
st.set_page_config(
    page_title="Dark Castle: Ascensão",
    page_icon="⚔️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

init_db()


# ============================================================
# CSS GLOBAL — DARK SHONEN + CENÁRIOS EXTERNOS ASSOMBRADOS
# ============================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel+Decorative:wght@700;900&family=Noto+Sans+JP:wght@700;900&family=Rajdhani:wght@600;700&display=swap');

:root {
  --crimson:#ff1e42; --crimson-dk:#8b0018;
  --gold:#f5c542; --gold-lt:#ffe484;
  --cyan:#00f0ff; --purple:#b84dff; --green:#00ff88;
  --ink:#050408; --panel:#110d16; --panel2:#1a1322;
  --text:#efe6dd; --muted:#9a8da3;
}

html, body, [data-testid="stAppViewContainer"] {
  background-color: #060409 !important;
  color: var(--text);
  font-family: 'Rajdhani', sans-serif;
}

[data-testid="stAppViewContainer"] {
  background-image:
    radial-gradient(circle at 50% -10%, rgba(255, 30, 66, 0.22), transparent 55%),
    radial-gradient(rgba(255, 255, 255, 0.04) 1px, transparent 1px);
  background-size: 100% 100%, 10px 10px;
}

#MainMenu, footer, header, [data-testid="stToolbar"],
[data-testid="stDecoration"], [data-testid="stStatusWidget"] { display: none !important; }

[data-testid="block-container"] {
  padding: 1rem 1rem 3rem;
  max-width: 840px;
  margin: auto;
  position: relative;
  z-index: 3;
}

/* ── CENÁRIOS EXTERNOS NAS LATERAIS (SOMENTE NOS NÍVEIS) ── */
.castle-side-scene {
  position: fixed;
  top: 0;
  bottom: 0;
  width: calc((100vw - 850px) / 2);
  min-width: 120px;
  pointer-events: none;
  z-index: 1;
  overflow: hidden;
}
.castle-side-left {
  left: 0;
  -webkit-mask-image: linear-gradient(to right, rgba(0,0,0,1) 72%, rgba(0,0,0,0) 100%);
  mask-image: linear-gradient(to right, rgba(0,0,0,1) 72%, rgba(0,0,0,0) 100%);
}
.castle-side-right {
  right: 0;
  -webkit-mask-image: linear-gradient(to left, rgba(0,0,0,1) 72%, rgba(0,0,0,0) 100%);
  mask-image: linear-gradient(to left, rgba(0,0,0,1) 72%, rgba(0,0,0,0) 100%);
}
.side-svg {
  width: 100%;
  height: 100%;
  display: block;
}
@media (max-width: 1120px) {
  .castle-side-scene { display: none !important; }
}

/* Animações do cenário externo (nuvens, corvos, neblina, raios e olhos) */
@keyframes cloud-drift-a {
  0%   { transform: translateX(-160px); }
  100% { transform: translateX(460px); }
}
@keyframes cloud-drift-b {
  0%   { transform: translateX(440px); }
  100% { transform: translateX(-180px); }
}
@keyframes crow-fly-a {
  0%   { transform: translate(420px, 28px) scale(0.85); opacity: 0; }
  12%  { opacity: 0.95; }
  50%  { transform: translate(160px, -18px) scale(1.05); }
  88%  { opacity: 0.95; }
  100% { transform: translate(-90px, 14px) scale(0.9); opacity: 0; }
}
@keyframes crow-fly-b {
  0%   { transform: translate(-80px, 18px) scaleX(-1) scale(0.75); opacity: 0; }
  15%  { opacity: 0.9; }
  55%  { transform: translate(190px, -24px) scaleX(-1) scale(0.95); }
  88%  { opacity: 0.9; }
  100% { transform: translate(430px, 8px) scaleX(-1) scale(0.8); opacity: 0; }
}
@keyframes wing-flap {
  0%, 100% { transform: scaleY(1); }
  50%      { transform: scaleY(0.32); }
}
@keyframes fog-pulse {
  0%, 100% { transform: translateX(-14px); opacity: 0.45; }
  50%      { transform: translateX(18px);  opacity: 0.78; }
}
@keyframes moon-breathe {
  0%, 100% { opacity: 0.85; transform: scale(1); }
  50%      { opacity: 1;    transform: scale(1.04); }
}
@keyframes storm-flash {
  0%, 84%, 100% { opacity: 0; }
  86%           { opacity: 0.42; }
  88%           { opacity: 0.05; }
  90%           { opacity: 0.65; }
  93%           { opacity: 0; }
}
@keyframes eye-blink {
  0%, 42%, 48%, 100% { opacity: 0.95; }
  45%                { opacity: 0.08; }
}

.cloud-a   { animation: cloud-drift-a var(--cloud-spd, 28s) linear infinite; }
.cloud-b   { animation: cloud-drift-b calc(var(--cloud-spd, 28s) * 1.35) linear infinite; }
.cloud-c   { animation: cloud-drift-a calc(var(--cloud-spd, 28s) * 0.82) linear infinite -9s; }
.fog-layer { animation: fog-pulse 9s ease-in-out infinite; }
.moon-glow { transform-origin: center; animation: moon-breathe 5s ease-in-out infinite; }
.bolt-flash { animation: storm-flash var(--bolt-spd, 6.5s) ease-in-out infinite; }
.forest-eye { animation: eye-blink 4.2s ease-in-out infinite; }
.crow-a    { animation: crow-fly-a var(--crow-spd, 11s) linear infinite; }
.crow-b    { animation: crow-fly-b calc(var(--crow-spd, 11s) * 1.25) linear infinite; }
.crow-wing { transform-box: fill-box; transform-origin: center; animation: wing-flap 0.42s ease-in-out infinite; }

/* ── INPUTS & SELECTS ── */
div[data-testid="stTextInput"] input {
  background: #0e0a15 !important; color: #fff !important;
  border: 2px solid #f5c542 !important; border-radius: 3px !important;
  font-family: 'Rajdhani', sans-serif !important; font-weight: 700 !important;
  font-size: .98rem !important; box-shadow: 3px 3px 0 #000 !important;
}
div[data-testid="stTextInput"] label {
  color: var(--gold-lt) !important; font-family: 'Cinzel Decorative', serif !important;
  font-size: .78rem !important; letter-spacing: .1em !important;
}

/* ── TABS ── */
.stTabs [data-baseweb="tab-list"] {
  gap: 6px; background: #0c0910; border: 2px solid #261c30;
  padding: 5px; clip-path: polygon(8px 0, 100% 0, calc(100% - 8px) 100%, 0 100%);
}
.stTabs [data-baseweb="tab"] {
  font-family: 'Rajdhani', sans-serif; font-weight: 700; font-size: .92rem;
  letter-spacing: .12em; color: var(--muted); background: transparent;
  padding: 7px 16px; text-transform: uppercase;
}
.stTabs [aria-selected="true"] {
  background: linear-gradient(110deg, #8b0018, #ff1e42) !important;
  color: #fff !important;
  clip-path: polygon(6px 0, 100% 0, calc(100% - 6px) 100%, 0 100%);
  text-shadow: 0 1px 4px rgba(0,0,0,.8);
}
.stTabs [data-baseweb="tab-panel"] { padding-top: .9rem; }

/* ── BOTÕES ── */
div[data-testid="stButton"] > button {
  font-family: 'Rajdhani', sans-serif !important;
  font-weight: 700 !important; font-size: .88rem !important;
  letter-spacing: .09em !important; text-transform: uppercase;
  width: 100% !important; padding: 10px 10px !important; border-radius: 3px !important;
  color: #fff !important;
  background: linear-gradient(135deg, #251a30 0%, #150e1c 100%) !important;
  border: 2px solid #f5c542 !important;
  box-shadow: 4px 4px 0 #000 !important;
  transition: transform .1s ease, box-shadow .1s ease, filter .15s ease !important;
}
div[data-testid="stButton"] > button:hover {
  transform: translate(-1px, -1px) !important;
  box-shadow: 5px 5px 0 #000, 0 0 14px rgba(245, 197, 66, .35) !important;
  filter: brightness(1.12);
}
div[data-testid="stButton"] > button:active {
  transform: translate(2px, 2px) !important;
  box-shadow: 1px 1px 0 #000 !important;
}
div[data-testid="stButton"] > button:disabled {
  opacity: .38 !important; border-color: #463a52 !important;
  box-shadow: 2px 2px 0 #000 !important; transform: none !important;
}

.btn-atk div[data-testid="stButton"] > button {
  background: linear-gradient(135deg, #c90f2e 0%, #6b0014 100%) !important;
  border-color: #ff6b81 !important;
}
.btn-skill div[data-testid="stButton"] > button {
  background: linear-gradient(135deg, #0077a8 0%, #062d4d 100%) !important;
  border-color: #00f0ff !important;
}
.btn-def div[data-testid="stButton"] > button {
  background: linear-gradient(135deg, #8a6408 0%, #3d2b02 100%) !important;
  border-color: #ffe484 !important;
}
.btn-ult-ready div[data-testid="stButton"] > button {
  background: linear-gradient(115deg, #7b1fa2 0%, #ff1e42 50%, #f5c542 100%) !important;
  border-color: #fff !important;
  animation: ult-pulse 1.1s ease-in-out infinite;
}
@keyframes ult-pulse {
  0%, 100% { box-shadow: 4px 4px 0 #000, 0 0 12px rgba(255, 30, 66, .75); }
  50%      { box-shadow: 4px 4px 0 #000, 0 0 26px rgba(245, 197, 66, 1); }
}

/* ── TÍTULO & ANDAR ── */
.castle-title {
  font-family: 'Cinzel Decorative', serif; font-weight: 900;
  font-size: clamp(2.4rem, 7.5vw, 4.3rem); text-align: center; line-height: 1.05;
  color: #fff; text-transform: uppercase; letter-spacing: .06em;
  text-shadow: 4px 4px 0 #000, -2px -2px 0 #ff1e42, 0 0 28px rgba(255,30,66,.55);
  margin: 0;
}
.castle-jp {
  font-family: 'Noto Sans JP', sans-serif; font-weight: 900; font-size: .85rem;
  letter-spacing: .45em; text-align: center; color: var(--crimson);
  text-shadow: 0 0 12px rgba(255,30,66,.6); margin: 4px 0 14px;
}
.floor-wrapper { text-align: center; margin-bottom: 12px; }
.floor-badge {
  display: inline-flex; align-items: center; gap: 10px;
  background: linear-gradient(110deg, #16101e, #2a1020);
  border: 2px solid var(--crimson); padding: 6px 26px;
  transform: skewX(-12deg); box-shadow: 5px 5px 0 #000;
}
.floor-badge span {
  transform: skewX(12deg); font-family: 'Cinzel Decorative', serif;
  font-weight: 900; font-size: 1rem; letter-spacing: .14em; color: #fff;
}
.floor-jp-tag { color: var(--gold) !important; font-family: 'Noto Sans JP', sans-serif !important; font-size: .78rem !important; }
.floor-zone-sub {
  font-size: .74rem; color: #b5a3c4; letter-spacing: .2em;
  text-transform: uppercase; margin-top: 4px;
}

/* ── RANKING & ESTATÍSTICAS NO MENU ── */
.kpi-grid {
  display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; margin-bottom: 14px;
}
.kpi-box {
  background: linear-gradient(145deg, #171022, #0d0814);
  border: 2px solid #352445; border-top: 3px solid var(--crimson);
  padding: 10px 8px; text-align: center; box-shadow: 4px 4px 0 #000;
}
.kpi-val { font-family: 'Cinzel Decorative', serif; font-size: 1.15rem; font-weight: 900; color: var(--gold-lt); }
.kpi-lbl { font-size: .7rem; color: var(--muted); text-transform: uppercase; letter-spacing: .08em; margin-top: 2px; }

.rank-table {
  width: 100%; border-collapse: collapse; margin-top: 8px; font-size: .82rem;
  background: #0d0914; border: 2px solid #352445; box-shadow: 5px 5px 0 #000;
}
.rank-table th {
  background: linear-gradient(90deg, #2a0d1c, #180c24); color: var(--gold-lt);
  font-family: 'Cinzel Decorative', serif; font-size: .7rem; letter-spacing: .08em;
  padding: 9px 8px; text-align: left; border-bottom: 2px solid var(--crimson);
}
.rank-table td {
  padding: 8px; border-bottom: 1px solid rgba(255,255,255,.06); color: #ece2f5;
}
.rank-table tr.top1 td { background: rgba(245, 197, 66, .12); color: #fff; font-weight: 700; }
.rank-table tr.top2 td { background: rgba(200, 210, 225, .08); }
.rank-table tr.top3 td { background: rgba(205, 127, 50, .09); }
.score-pill {
  display: inline-block; background: rgba(255, 30, 66, .2); border: 1px solid var(--crimson);
  color: #fff; padding: 1px 8px; font-weight: 700; transform: skewX(-10deg);
}
.balance-note {
  font-size: .76rem; color: #b5a6c4; background: #100b18;
  border-left: 3px solid var(--cyan); padding: 8px 12px; margin-top: 10px;
}

/* ── HUD HERÓI ── */
.hero-hud {
  background: linear-gradient(135deg, rgba(23,16,31,.94) 0%, rgba(13,9,18,.96) 100%);
  border: 2px solid #352445; border-left: 5px solid var(--crimson);
  padding: 14px 16px; margin-bottom: 12px; position: relative;
  box-shadow: 6px 6px 0 #000;
}
.hero-hud.low-hp {
  border-color: var(--crimson);
  box-shadow: 6px 6px 0 #000, inset 0 0 30px rgba(255, 30, 66, .25);
}
.hero-name {
  font-family: 'Cinzel Decorative', serif; font-size: .92rem; font-weight: 900;
  color: #fff; letter-spacing: .06em; text-shadow: 2px 2px 0 #000;
}
.hero-gold {
  font-family: 'Rajdhani', sans-serif; font-weight: 700; font-size: .95rem;
  color: var(--gold-lt); background: #09060d; border: 1px solid var(--gold);
  padding: 1px 10px; transform: skewX(-10deg); display: inline-block;
}
.hits-pill {
  font-family: 'Rajdhani', sans-serif; font-weight: 700; font-size: .88rem;
  color: #00f0ff; background: #09060d; border: 1px solid var(--cyan);
  padding: 1px 10px; transform: skewX(-10deg); display: inline-block; margin-right: 6px;
}
.stat-row { display: flex; align-items: center; gap: 10px; margin: 5px 0; }
.stat-label { font-size: .76rem; font-weight: 700; letter-spacing: .08em; color: var(--muted); min-width: 82px; }
.bar-wrap {
  flex: 1; height: 12px; background: #07050a; border: 1.5px solid #3a2d4a;
  transform: skewX(-16deg); overflow: hidden; box-shadow: inset 0 2px 4px #000;
}
.bar-fill-hp { height: 100%; background: linear-gradient(90deg, #9b001c, #ff1e42 65%, #ff758c); transition: width .35s ease; }
.bar-fill-mp { height: 100%; background: linear-gradient(90deg, #004e89, #00b4d8 65%, #80f4ff); transition: width .35s ease; }
.bar-fill-od { height: 100%; background: linear-gradient(90deg, #6a00f4, #d500f9 60%, #ffe484); transition: width .35s ease; }
.stat-val { font-size: .82rem; font-weight: 700; color: #fff; min-width: 68px; text-align: right; }

.equip-row {
  margin-top: 9px; padding-top: 8px; border-top: 1px dashed rgba(255,255,255,.14);
  display: flex; flex-wrap: wrap; gap: 12px; font-size: .78rem; color: var(--muted);
}
.equip-val { font-weight: 700; }
.relic-strip { margin-top: 8px; display: flex; flex-wrap: wrap; gap: 6px; }
.relic-pill {
  font-size: .72rem; font-weight: 700; padding: 2px 9px;
  background: rgba(184, 77, 255, .16); border: 1.5px solid var(--purple);
  color: #ebd1ff; transform: skewX(-8deg);
}
.fury-badge {
  display: inline-block; background: var(--crimson); color: #fff; font-size: .68rem;
  font-weight: 700; padding: 1px 8px; border: 1px solid #fff;
  transform: skewX(-10deg); animation: pulse-red .8s infinite;
}
.buff-badge {
  display: inline-block; background: rgba(0, 240, 255, .15); border: 1px solid var(--cyan);
  color: var(--cyan); font-size: .68rem; font-weight: 700; padding: 1px 7px;
  transform: skewX(-10deg); margin-left: 4px;
}
@keyframes pulse-red { 0%,100% { box-shadow: 0 0 6px var(--crimson); } 50% { box-shadow: 0 0 18px #ff5277; } }

/* ── BARRA INIMIGO ── */
.enemy-stats-bar {
  background: linear-gradient(135deg, #1b0b12, #0d070c);
  border: 2px solid #591625; border-right: 5px solid var(--crimson);
  padding: 10px 14px; margin-bottom: 12px; box-shadow: 5px 5px 0 #000;
  font-size: .82rem; color: #e2c9d2;
}
.enemy-top-line { display: flex; flex-wrap: wrap; gap: 12px; align-items: center; margin-bottom: 6px; }
.enemy-intent-box {
  display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center;
  padding-top: 7px; border-top: 1px dashed rgba(255,255,255,.15); font-size: .8rem;
}
.intent-danger { color: #ff4757; font-weight: 700; text-shadow: 0 0 10px rgba(255,71,87,.7); }
.intent-normal { color: var(--gold-lt); font-weight: 700; }
.intent-status { color: #ff9f43; font-weight: 700; }
.intent-def    { color: var(--cyan); font-weight: 700; }
.status-chip {
  display: inline-block; font-size: .7rem; padding: 1px 8px; margin-right: 4px;
  font-weight: 700; transform: skewX(-8deg); border: 1px solid;
}
.st-bleed  { background: rgba(255,30,66,.22); border-color: #ff4757; color: #ff99a8; }
.st-burn   { background: rgba(255,159,67,.22); border-color: #ff9f43; color: #ffd8a8; }
.st-poison { background: rgba(0,255,136,.18); border-color: #00ff88; color: #b9f6ca; }
.st-vuln   { background: rgba(184,77,255,.28); border-color: #d580ff; color: #f3d1ff; }
.st-stun   { background: rgba(245,197,66,.24); border-color: #ffe484; color: #fff59d; }
.boss-tag  {
  background: linear-gradient(90deg, #ff1e42, #ff6d00); color: #fff; font-size: .68rem;
  font-weight: 700; padding: 1px 8px; border: 1px solid #fff; transform: skewX(-10deg);
}

/* ── CARDS MANGÁ ── */
.manga-card {
  background: linear-gradient(140deg, #171020 0%, #0d0914 100%);
  border: 2px solid #352445; padding: 14px; margin-bottom: 10px;
  box-shadow: 5px 5px 0 #000; position: relative;
}
.manga-card.rare { border-color: var(--cyan); box-shadow: 5px 5px 0 #000, 0 0 14px rgba(0,240,255,.16); }
.manga-card.event { border-color: var(--purple); border-left: 5px solid var(--purple); }
.class-name { font-family: 'Cinzel Decorative', serif; font-size: .92rem; color: var(--gold-lt); font-weight: 900; margin-bottom: 5px; }
.class-desc { font-size: .78rem; color: #b7a8c4; line-height: 1.45; margin-bottom: 9px; }
.class-meta-mini { font-size: .72rem; color: #00f0ff; margin-top: 6px; padding-top: 5px; border-top: 1px dashed rgba(255,255,255,.1); }
.cs-stat-row { display: flex; align-items: center; gap: 8px; margin-bottom: 4px; }
.cs-stat-label { font-size: .72rem; font-weight: 700; color: var(--muted); min-width: 72px; text-transform: uppercase; }
.cs-stat-bar-bg { flex: 1; height: 7px; background: #08050c; border: 1px solid #332642; transform: skewX(-14deg); overflow: hidden; }
.cs-stat-bar-fill { height: 100%; background: linear-gradient(90deg, var(--crimson), var(--gold)); }

.lore-card {
  background: #0e0a14; border: 2px solid #2f223d; border-left: 5px solid var(--gold);
  padding: 14px 16px; margin: 10px 0 14px; font-size: .85rem; color: #c7b8d1;
  line-height: 1.55; box-shadow: 5px 5px 0 #000;
}
.lore-title { font-family: 'Cinzel Decorative', serif; font-size: .86rem; color: var(--gold-lt); display: block; margin-bottom: 5px; }

.inv-item { display: flex; align-items: center; gap: 10px; }
.inv-name { font-size: .88rem; font-weight: 700; color: #fff; }
.inv-attr { font-size: .76rem; color: var(--muted); }
.price-tag {
  background: #09060d; border: 1.5px solid var(--gold); color: var(--gold-lt);
  padding: 1px 10px; font-size: .82rem; font-weight: 700; transform: skewX(-10deg);
}

.log-wrap {
  background: #09060d; border: 2px solid #261b33; padding: 10px 14px;
  margin-top: 14px; max-height: 145px; overflow-y: auto; box-shadow: 4px 4px 0 #000;
}
.log-line { font-size: .8rem; color: #8c7e99; line-height: 1.55; border-bottom: 1px solid rgba(255,255,255,.05); padding: 2px 0; }
.log-line:first-child { color: #fff; font-weight: 700; }
.log-line.crit { color: #ff5277; } .log-line.loot { color: var(--gold-lt); }
.log-line.level { color: var(--green); } .log-line.magic { color: var(--cyan); }
.log-line.ult { color: #e2a8ff; font-weight: 700; }

.gameover-wrap { text-align: center; padding: 22px 16px; }
.gameover-title {
  font-family: 'Cinzel Decorative', serif; font-size: 3.1rem; font-weight: 900;
  color: var(--crimson); text-shadow: 4px 4px 0 #000, 0 0 28px rgba(255,30,66,.8);
}
.gameover-stats {
  background: #120c18; border: 2px solid var(--crimson); padding: 18px;
  margin: 16px auto; max-width: 360px; font-size: .92rem; line-height: 1.85;
  box-shadow: 6px 6px 0 #000;
}
.section-hdr {
  font-family: 'Cinzel Decorative', serif; font-size: .8rem; letter-spacing: .16em;
  text-transform: uppercase; color: var(--gold); margin: 8px 0 10px;
  border-bottom: 2px solid #2a1d38; padding-bottom: 5px;
}
.skill-hint { font-size: .76rem; color: #a89ab5; text-align: center; margin-top: 6px; }
@media (max-width: 600px) { .kpi-grid { grid-template-columns: repeat(2, 1fr); } }
</style>
""", unsafe_allow_html=True)


# ============================================================
# TEMAS PROGRESSIVOS POR ANDAR (EXTERIOR + INTERIOR DO CASTELO)
# ============================================================
FLOOR_THEMES = {
    1: {
        "zone": "Pátio das Sombras · Masmorra Inferior",
        "sky_top": "#070b18", "sky_mid": "#11182c", "sky_bot": "#090a14",
        "moon_core": "#e8eefc", "moon_edge": "#8fa3cc", "moon_glow": "rgba(180,205,255,0.45)",
        "eclipse": False, "cloud_color": "#1a2238", "cloud_speed": "30s",
        "fog_color": "rgba(120,145,190,0.22)",
        "mountain_far": "#0d1221", "mountain_near": "#070912", "tree_color": "#05070e",
        "crow_count": 3, "crow_speed": "13s", "crow_eyes": False, "forest_eyes": 0,
        "lightning": False, "bolt_color": "#c9e2ff", "bolt_speed": "9s",
        "wall_top": "#161926", "wall_bot": "#0a0b12", "brick_line": "rgba(255,255,255,0.06)",
        "arch_fill": "#0d101a", "window_glow": "#28395e", "torch_core": "#ffd479",
        "torch_halo": "rgba(255,155,55,0.45)", "floor_accent": "#9aa8c7",
    },
    2: {
        "zone": "Cripta dos Lamentos · Galeria dos Ossos",
        "sky_top": "#0d061a", "sky_mid": "#1f0e38", "sky_bot": "#0a0612",
        "moon_core": "#e3ccff", "moon_edge": "#8a52cc", "moon_glow": "rgba(166,95,255,0.52)",
        "eclipse": False, "cloud_color": "#261542", "cloud_speed": "24s",
        "fog_color": "rgba(138,70,210,0.28)",
        "mountain_far": "#150b26", "mountain_near": "#0b0614", "tree_color": "#07030d",
        "crow_count": 4, "crow_speed": "11s", "crow_eyes": False, "forest_eyes": 2,
        "lightning": False, "bolt_color": "#d7a8ff", "bolt_speed": "8s",
        "wall_top": "#1c112b", "wall_bot": "#0a0612", "brick_line": "rgba(200,150,255,0.07)",
        "arch_fill": "#10091c", "window_glow": "#3c1c66", "torch_core": "#c77dff",
        "torch_halo": "rgba(175,80,255,0.5)", "floor_accent": "#b84dff",
    },
    3: {
        "zone": "Salão Rubro · Catedral Profanada",
        "sky_top": "#1a050c", "sky_mid": "#3b0a17", "sky_bot": "#120408",
        "moon_core": "#ff9e9e", "moon_edge": "#d91636", "moon_glow": "rgba(255,40,70,0.62)",
        "eclipse": False, "cloud_color": "#3d121d", "cloud_speed": "18s",
        "fog_color": "rgba(200,30,55,0.30)",
        "mountain_far": "#220911", "mountain_near": "#120408", "tree_color": "#0a0205",
        "crow_count": 5, "crow_speed": "9s", "crow_eyes": True, "forest_eyes": 4,
        "lightning": True, "bolt_color": "#ff99aa", "bolt_speed": "7s",
        "wall_top": "#2b0b15", "wall_bot": "#0d0407", "brick_line": "rgba(255,110,130,0.08)",
        "arch_fill": "#17060b", "window_glow": "#660e23", "torch_core": "#ff5252",
        "torch_halo": "rgba(255,35,60,0.55)", "floor_accent": "#ff1e42",
    },
    4: {
        "zone": "Torre da Fornalha · Abismo Flamejante",
        "sky_top": "#1c0402", "sky_mid": "#4a1005", "sky_bot": "#140402",
        "moon_core": "#ff7a33", "moon_edge": "#b80014", "moon_glow": "rgba(255,85,20,0.72)",
        "eclipse": False, "cloud_color": "#45140a", "cloud_speed": "14s",
        "fog_color": "rgba(255,75,20,0.34)",
        "mountain_far": "#260904", "mountain_near": "#140402", "tree_color": "#0a0201",
        "crow_count": 6, "crow_speed": "7.5s", "crow_eyes": True, "forest_eyes": 6,
        "lightning": True, "bolt_color": "#ffcc66", "bolt_speed": "5s",
        "wall_top": "#300c06", "wall_bot": "#100402", "brick_line": "rgba(255,140,60,0.10)",
        "arch_fill": "#190603", "window_glow": "#7a1f05", "torch_core": "#ff9100",
        "torch_halo": "rgba(255,100,0,0.62)", "floor_accent": "#ff6d00",
    },
    5: {
        "zone": "Pináculo do Eclipse · Trono do Rei Eterno",
        "sky_top": "#070005", "sky_mid": "#2b0014", "sky_bot": "#0a0006",
        "moon_core": "#050206", "moon_edge": "#ff0a37", "moon_glow": "rgba(255,10,55,0.88)",
        "eclipse": True, "cloud_color": "#2b0614", "cloud_speed": "10s",
        "fog_color": "rgba(255,10,60,0.38)",
        "mountain_far": "#17030a", "mountain_near": "#0a0105", "tree_color": "#040002",
        "crow_count": 7, "crow_speed": "6.2s", "crow_eyes": True, "forest_eyes": 8,
        "lightning": True, "bolt_color": "#ff335c", "bolt_speed": "3.8s",
        "wall_top": "#1f020d", "wall_bot": "#050105", "brick_line": "rgba(255,30,70,0.12)",
        "arch_fill": "#110108", "window_glow": "#8a0022", "torch_core": "#ff1e42",
        "torch_halo": "rgba(255,0,60,0.72)", "floor_accent": "#ff1e42",
    },
}


# ============================================================
# CONSTANTES DE CLASSES (COM FATOR DE BALANCEAMENTO DO RANKING)
# ============================================================
CLASSES = {
    "Guerreiro": {
        "icon": "🛡️", "jp": "騎士", "color": "#f5c542",
        "rank_weight": 0.82,
        "hp": 190, "mana": 45, "atk": 14, "def_val": 9,
        "weapon": {"name": "Espada Curta",  "atk": 14, "type": "weapon", "rarity": "comum", "value": 30},
        "armor":  {"name": "Cota de Ferro", "def": 9,  "type": "armor",  "rarity": "comum", "value": 25},
        "desc": "Passiva: 20% bloqueio. Técnica: Golpe Escudado (quebra 2 de Postura). Ultimate: Bastião Absoluto.",
        "skill_name": "Golpe Escudado", "skill_cost": 15,
        "skill_desc": "Dano + quebra 2 de Postura + reduz 30% do dano neste turno.",
        "ult_name": "Bastião Absoluto", "ult_jp": "絶対防壁",
        "ult_desc": "Golpe pesado + cura 30% HP + anula e contra-ataca o próximo golpe.",
        "stats": {"força": 4, "agilidade": 2, "magia": 2},
    },
    "Mago": {
        "icon": "🔮", "jp": "魔導士", "color": "#00f0ff",
        "rank_weight": 1.08,
        "hp": 100, "mana": 140, "atk": 10, "def_val": 3,
        "weapon": {"name": "Cajado Aprendiz", "atk": 10, "type": "weapon", "rarity": "comum", "value": 30},
        "armor":  {"name": "Manto de Linho",  "def": 3,  "type": "armor",  "rarity": "comum", "value": 20},
        "desc": "Passiva: Itens RAROS +70% poder mágico. Técnica: Chama Arcana (Queimadura). Ultimate: Domínio do Vazio.",
        "skill_name": "Chama Arcana", "skill_cost": 15,
        "skill_desc": "Alto dano mágico + Queimadura (2 turnos, -20% ATK inimigo).",
        "ult_name": "Domínio do Vazio", "ult_jp": "虚無領域",
        "ult_desc": "Explosão arcana massiva + Queimadura + próxima Técnica grátis.",
        "stats": {"força": 1, "agilidade": 2, "magia": 5},
    },
    "Berserker": {
        "icon": "🪓", "jp": "狂戦士", "color": "#ff1e42",
        "rank_weight": 1.00,
        "hp": 230, "mana": 35, "atk": 13, "def_val": 4,
        "weapon": {"name": "Machado Gasto",  "atk": 13, "type": "weapon", "rarity": "comum", "value": 30},
        "armor":  {"name": "Pelagem Grossa", "def": 4,  "type": "armor",  "rarity": "comum", "value": 20},
        "desc": "Passiva: <25% HP ativa Fúria (+85% dano). Técnica: Corte Sangrento (Sangramento). Ultimate: Fúria Carmesim.",
        "skill_name": "Corte Sangrento", "skill_cost": 10,
        "skill_desc": "Sacrifica 6% HP por golpe brutal + Sangramento (3t) + 35% Despertar.",
        "ult_name": "Fúria Carmesim", "ult_jp": "紅蓮狂乱",
        "ult_desc": "Dano colossal escalado pelo HP perdido + roubo de vida de 35%.",
        "stats": {"força": 5, "agilidade": 3, "magia": 1},
    },
    "Assassino": {
        "icon": "🗡️", "jp": "暗殺者", "color": "#b84dff",
        "rank_weight": 0.95,
        "hp": 125, "mana": 65, "atk": 18, "def_val": 2,
        "weapon": {"name": "Adagas Duplas", "atk": 18, "type": "weapon", "rarity": "comum", "value": 30},
        "armor":  {"name": "Couro Negro",   "def": 2,  "type": "armor",  "rarity": "comum", "value": 20},
        "desc": "Passiva: 28% esquiva + 20% stun. Técnica: Lâmina Sombria (Veneno + Crítico em status). Ultimate: Mil Sombras.",
        "skill_name": "Lâmina Sombria", "skill_cost": 15,
        "skill_desc": "Aplica Veneno (3t). Crítico garantido se inimigo tiver status negativo.",
        "ult_name": "Corte das Mil Sombras", "ult_jp": "千影一閃",
        "ult_desc": "3 ataques rápidos + Sangramento + Stun garantido no alvo.",
        "stats": {"força": 3, "agilidade": 5, "magia": 2},
    },
}

ENEMIES = {
    1: [("Rato Gigante", 46, 9, "🐀"), ("Esqueleto Torto", 56, 11, "💀"), ("Goblin Bêbado", 50, 10, "👺")],
    2: [("Gárgula de Pedra", 90, 19, "🗿"), ("Espectro Faminto", 78, 22, "👻"), ("Verme Sombrio", 98, 17, "🪱")],
    3: [("Cavaleiro Corrompido", 140, 28, "⚔️"), ("Bruxa do Pântano", 120, 32, "🧙"), ("Golem de Lama", 160, 25, "🪨")],
    4: [("Dragão Menor", 195, 38, "🐉"), ("Lich Antigo", 175, 42, "☠️"), ("Senhor Vampiro", 185, 36, "🧛")],
    5: [("Lorde das Sombras", 260, 50, "👁️"), ("Arcanista Caído", 235, 54, "🌑"), ("O Devorador", 290, 46, "💀")],
}

BOSSES = {
    1: ("Guardião dos Ossos", 105, 14, "💀", 4),
    2: ("Gárgula Soberana", 170, 25, "🗿", 4),
    3: ("Cavaleiro do Eclipse", 250, 35, "⚔️", 5),
    4: ("Dragão Carmesim", 340, 46, "🐉", 5),
    5: ("Rei Eterno das Sombras", 470, 58, "👑", 6),
}

RELICS_POOL = [
    {"id": "lamina_sedenta",   "icon": "🩸", "name": "Lâmina Sedenta",
     "desc": "+30% de dano em ataques, mas perde 4% do HP máximo ao atacar."},
    {"id": "eco_arcano",       "icon": "🔮", "name": "Eco Arcano",
     "desc": "30% de chance de sua Técnica de Classe disparar uma segunda vez."},
    {"id": "instinto_sombrio", "icon": "💨", "name": "Instinto Sombrio",
     "desc": "+12% de esquiva. Esquivar ou dar Parry garante Crítico no próximo golpe."},
    {"id": "coracao_ferro",    "icon": "🛡️", "name": "Coração de Ferro",
     "desc": "+35 HP Máximo imediato e +6 DEF permanente."},
    {"id": "presa_vampiro",    "icon": "🦇", "name": "Presa do Vampiro",
     "desc": "Recupera 15% do HP máximo sempre que derrota um inimigo."},
    {"id": "foco_ki",          "icon": "⚡", "name": "Núcleo de Despertar",
     "desc": "Ganha +50% mais barra de Despertar (Overdrive) em todas as ações."},
    {"id": "lamina_toxica",    "icon": "☠️", "name": "Lâmina Tóxica",
     "desc": "Ataques básicos têm 35% de chance de aplicar Sangramento ou Veneno."},
    {"id": "quebrador",        "icon": "💥", "name": "Quebrador de Guarda",
     "desc": "+1 dano de Postura em Técnicas e +25% de dano contra alvos Vulneráveis."},
    {"id": "olho_carmesim",    "icon": "👁️", "name": "Olho Carmesim",
     "desc": "+20% de chance de Crítico (1.6x dano) em todos os golpes."},
]

MARKET_POOL = {
    "weapon": [
        {"name": "Espada Longa",      "atk": 36,  "price": 140, "type": "weapon", "rarity": "comum",    "value": 65},
        {"name": "Machado de Guerra", "atk": 44,  "price": 165, "type": "weapon", "rarity": "comum",    "value": 75},
        {"name": "Glaive Sombrio",    "atk": 56,  "price": 210, "type": "weapon", "rarity": "incomum",  "value": 95},
        {"name": "Lâmina da Ruína",   "atk": 80,  "price": 320, "type": "weapon", "rarity": "raro",     "value": 160},
        {"name": "DESTRUIDORA",       "atk": 135, "price": 540, "type": "weapon", "rarity": "lendário", "value": 270},
    ],
    "armor": [
        {"name": "Cota de Malha",       "def": 18, "price": 120, "type": "armor", "rarity": "comum",   "value": 55},
        {"name": "Escudo Cruzado",      "def": 26, "price": 160, "type": "armor", "rarity": "comum",   "value": 70},
        {"name": "Armadura das Trevas", "def": 36, "price": 220, "type": "armor", "rarity": "incomum", "value": 100},
        {"name": "Égide Arcana",        "def": 52, "price": 350, "type": "armor", "rarity": "raro",    "value": 175},
    ],
}

LORE_PER_FLOOR = {
    1: "O portão rangeu ao fechar atrás de você. O cheiro de ferro e pedra úmida anuncia o primeiro nível.",
    2: "As tochas queimam em violeta. Nas paredes da cripta, unhas rasgaram a rocha em desespero.",
    3: "A lua lá fora sangra. Vitrais quebrados refletem sombras que se movem antes dos monstros.",
    4: "Fendas incandescentes cortam o salão. Lá fora, tempestades e corvos cercam a torre maldita.",
    5: "Topo do castelo. O eclipse total engoliu o céu — o Trono Eterno espera o último sobrevivente.",
}

RARITY_COLORS = {
    "comum": "#e6d6c3", "incomum": "#00ff88", "raro": "#00f0ff", "lendário": "#ff9100",
}

ANIM_NONE        = ""
ANIM_HERO_ATTACK = "anim-hero-attack"
ANIM_HERO_MAGIC  = "anim-hero-magic"
ANIM_HERO_HIT    = "anim-hero-hit"
ANIM_HERO_DODGE  = "anim-hero-dodge"
ANIM_HERO_BLOCK  = "anim-hero-block"
ANIM_HERO_FURY   = "anim-hero-fury"
ANIM_HERO_DEATH  = "anim-hero-death"
ANIM_ENEMY_STUN  = "anim-enemy-stun"
ANIM_ENEMY_DEATH = "anim-enemy-death"


# ============================================================
# MÚSICA TEMA CONTÍNUA (INJETADA NO window.parent.document.head)
# ============================================================
BGM_BAR_HTML = r"""<!DOCTYPE html>
<html><head><meta charset="UTF-8">
<style>
@import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@700&display=swap');
* { box-sizing: border-box; margin: 0; padding: 0; }
body { background: transparent; overflow: hidden; font-family: 'Rajdhani', sans-serif; }
.audio-bar {
  display: flex; align-items: center; justify-content: space-between; gap: 10px;
  background: linear-gradient(90deg, #120b1a, #1d0d18, #120b1a);
  border: 2px solid #352445; border-left: 4px solid #ff1e42;
  padding: 6px 12px; color: #efe6dd; box-shadow: 4px 4px 0 #000;
}
.left-grp, .right-grp { display: flex; align-items: center; gap: 8px; }
.abtn {
  background: #09060d; color: #ffe484; border: 1.5px solid #f5c542;
  font-family: 'Rajdhani', sans-serif; font-weight: 700; font-size: 12px;
  letter-spacing: .08em; padding: 3px 10px; cursor: pointer;
  transform: skewX(-10deg); text-transform: uppercase;
}
.abtn.on { background: linear-gradient(110deg, #8b0018, #ff1e42); color: #fff; border-color: #fff; }
.abtn.sfx-on { background: #004e89; color: #00f0ff; border-color: #00f0ff; }
.mode-tag {
  font-size: 11px; color: #b8a7c7; letter-spacing: .1em; text-transform: uppercase;
}
.vol-wrap { display: flex; align-items: center; gap: 5px; font-size: 11px; color: #9a8da3; }
input[type=range] { width: 72px; accent-color: #ff1e42; cursor: pointer; }
</style>
</head>
<body>
<div class="audio-bar">
  <div class="left-grp">
    <button id="bgmBtn" class="abtn" onclick="toggleBgm()">🎵 MÚSICA TEMA: OFF</button>
    <span class="mode-tag" id="modeTag">__MODE_LABEL__</span>
  </div>
  <div class="right-grp">
    <div class="vol-wrap">
      <span>VOL</span>
      <input id="volSlider" type="range" min="5" max="100" value="45" oninput="setVol(this.value)">
    </div>
    <button id="sfxBtn" class="abtn" onclick="toggleSfx()">🔇 SFX OFF</button>
  </div>
</div>

<script type="text/plain" id="bgm-engine-src">
(function() {
  if (window.__DC_BGM && window.__DC_BGM.stop) {
    try { window.__DC_BGM.stop(); } catch (e) {}
  }
  if (window.__DC_BGM_V2) return;

  window.__DC_BGM_V2 = {
    ctx: null, master: null, noiseBuf: null, playing: false,
    mode: 'menu', step: 0, timer: null, volume: 0.45,

    midiToHz(m) { return 440 * Math.pow(2, (m - 69) / 12); },

    ensureCtx() {
      if (!this.ctx) {
        const AC = window.AudioContext || window.webkitAudioContext;
        this.ctx = new AC();
        this.master = this.ctx.createGain();
        this.master.gain.value = this.volume * 0.32;
        this.master.connect(this.ctx.destination);
        const sr = this.ctx.sampleRate;
        this.noiseBuf = this.ctx.createBuffer(1, sr * 0.4, sr);
        const d = this.noiseBuf.getChannelData(0);
        for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
      }
      if (this.ctx.state === 'suspended') this.ctx.resume();
    },

    kick(t, heavy) {
      const o = this.ctx.createOscillator(), g = this.ctx.createGain();
      o.type = 'sine';
      o.frequency.setValueAtTime(heavy ? 150 : 125, t);
      o.frequency.exponentialRampToValueAtTime(34, t + 0.12);
      g.gain.setValueAtTime(heavy ? 0.62 : 0.46, t);
      g.gain.exponentialRampToValueAtTime(0.001, t + 0.14);
      o.connect(g); g.connect(this.master);
      o.start(t); o.stop(t + 0.15);
    },

    snare(t, heavy) {
      const s = this.ctx.createBufferSource(); s.buffer = this.noiseBuf;
      const f = this.ctx.createBiquadFilter(); f.type = 'bandpass'; f.frequency.value = 1800; f.Q.value = 0.9;
      const g = this.ctx.createGain();
      g.gain.setValueAtTime(heavy ? 0.34 : 0.25, t);
      g.gain.exponentialRampToValueAtTime(0.001, t + 0.11);
      s.connect(f); f.connect(g); g.connect(this.master);
      s.start(t); s.stop(t + 0.12);
    },

    hat(t, vol) {
      const s = this.ctx.createBufferSource(); s.buffer = this.noiseBuf;
      const f = this.ctx.createBiquadFilter(); f.type = 'highpass'; f.frequency.value = 6500;
      const g = this.ctx.createGain();
      g.gain.setValueAtTime(vol, t);
      g.gain.exponentialRampToValueAtTime(0.001, t + 0.035);
      s.connect(f); f.connect(g); g.connect(this.master);
      s.start(t); s.stop(t + 0.04);
    },

    synthNote(t, midi, dur, type, cutoff, vol) {
      if (!midi) return;
      const o = this.ctx.createOscillator();
      const f = this.ctx.createBiquadFilter();
      const g = this.ctx.createGain();
      o.type = type;
      o.frequency.setValueAtTime(this.midiToHz(midi), t);
      f.type = 'lowpass';
      f.frequency.setValueAtTime(cutoff, t);
      f.frequency.exponentialRampToValueAtTime(Math.max(220, cutoff * 0.35), t + dur);
      g.gain.setValueAtTime(0.001, t);
      g.gain.linearRampToValueAtTime(vol, t + 0.012);
      g.gain.exponentialRampToValueAtTime(0.001, t + dur);
      o.connect(f); f.connect(g); g.connect(this.master);
      o.start(t); o.stop(t + dur + 0.02);
    },

    tick() {
      if (!this.playing || !this.ctx) return;
      if (this.ctx.state === 'suspended') this.ctx.resume();
      const t = this.ctx.currentTime + 0.02;
      const s = this.step % 32;
      const m = this.mode;

      if (m === 'menu') {
        const bass = [38,0,0,0, 38,0,41,0, 34,0,0,0, 36,0,33,0, 38,0,0,0, 41,0,43,0, 34,0,36,0, 33,0,0,0];
        const arp  = [62,65,69,74, 69,65,62,65, 58,62,65,70, 60,64,67,69, 62,65,69,74, 72,69,65,62, 58,62,65,69, 61,64,69,64];
        if (s % 8 === 0) this.kick(t, false);
        this.synthNote(t, bass[s], 0.42, 'sawtooth', 520, 0.22);
        this.synthNote(t, arp[s],  0.22, 'triangle', 1800, 0.13);
      } else if (m === 'battle') {
        const bass = [38,38,50,38, 38,38,41,43, 34,34,46,34, 36,36,48,36, 38,38,50,38, 41,41,43,41, 34,34,36,36, 33,33,45,33];
        const lead = [62,0,65,67, 69,0,74,0, 72,70,69,67, 65,0,67,69, 62,0,65,67, 69,0,70,72, 74,0,72,70, 69,0,67,65];
        if ([0,6,8,14,16,22,24,30].includes(s)) this.kick(t, false);
        if ([4,12,20,28].includes(s)) this.snare(t, false);
        if (s % 2 === 0) this.hat(t, s % 4 === 2 ? 0.11 : 0.05);
        this.synthNote(t, bass[s], 0.14, 'sawtooth', 760, 0.24);
        this.synthNote(t, lead[s], 0.20, 'square',   2400, 0.12);
      } else if (m === 'boss') {
        const bass = [38,38,39,38, 38,44,38,39, 34,34,35,34, 33,33,39,38, 38,38,50,38, 39,39,51,39, 43,43,41,41, 39,38,33,38];
        const lead = [74,0,75,74, 70,69,66,69, 70,0,74,75, 77,75,74,0, 74,75,74,70, 69,66,69,70, 74,75,78,75, 74,70,69,66];
        if ([0,3,6,8,10,14,16,19,22,24,26,30].includes(s)) this.kick(t, true);
        if ([4,12,20,28,31].includes(s)) this.snare(t, true);
        this.hat(t, s % 2 === 0 ? 0.12 : 0.06);
        this.synthNote(t, bass[s], 0.12, 'sawtooth', 980, 0.28);
        this.synthNote(t, lead[s], 0.16, 'sawtooth', 3200, 0.14);
      } else if (m === 'victory') {
        const bass = [38,0,45,0, 43,0,45,0, 42,0,45,0, 43,0,45,0, 38,0,45,0, 43,0,47,0, 45,0,43,0, 38,0,0,0];
        const lead = [62,66,69,74, 0,71,69,66, 67,71,74,76, 0,74,71,69, 62,66,69,74, 76,74,71,69, 71,74,76,78, 74,0,0,0];
        if (s % 4 === 0) this.kick(t, false);
        if (s % 8 === 4) this.snare(t, false);
        this.synthNote(t, bass[s], 0.26, 'triangle', 900, 0.24);
        this.synthNote(t, lead[s], 0.24, 'triangle', 2800, 0.15);
      }
      this.step = (this.step + 1) % 32;
    },

    stepMs() {
      const bpm = this.mode === 'boss' ? 156 : (this.mode === 'battle' ? 138 : (this.mode === 'victory' ? 122 : 106));
      return (60 / bpm / 4) * 1000;
    },

    restartLoop() {
      if (this.timer) { window.clearInterval(this.timer); this.timer = null; }
      if (!this.playing) return;
      this.timer = window.setInterval(() => this.tick(), this.stepMs());
    },

    setMode(newMode) {
      if (this.mode !== newMode) {
        this.mode = newMode;
        if (this.playing) this.restartLoop();
      }
    },

    setVolume(v) {
      this.volume = Math.max(0.05, Math.min(1, v));
      if (this.master && this.ctx) {
        this.master.gain.setTargetAtTime(this.volume * 0.32, this.ctx.currentTime, 0.04);
      }
    },

    start() {
      this.ensureCtx();
      this.playing = true;
      this.tick();
      this.restartLoop();
    },

    stop() {
      this.playing = false;
      if (this.timer) { window.clearInterval(this.timer); this.timer = null; }
    }
  };
})();
</script>

<script>
const TARGET_MODE = "__BGM_MODE__";
const engineSrc = document.getElementById('bgm-engine-src').textContent;

let HOST = window;
try {
  if (window.parent && window.parent.document && window.parent.document.head) {
    HOST = window.parent;
    if (!HOST.__DC_BGM_V2) {
      const s = HOST.document.createElement('script');
      s.id = 'dc-bgm-engine-v2';
      s.textContent = engineSrc;
      HOST.document.head.appendChild(s);
    }
  }
} catch (e) { HOST = window; }

if (!HOST.__DC_BGM_V2) { (new Function(engineSrc))(); }

const BGM = HOST.__DC_BGM_V2;
const bgmBtn = document.getElementById('bgmBtn');
const sfxBtn = document.getElementById('sfxBtn');
const volSlider = document.getElementById('volSlider');

const savedVol = parseInt(localStorage.getItem('dc_bgm_vol') || '45', 10);
volSlider.value = savedVol;
BGM.setVolume(savedVol / 100);
BGM.setMode(TARGET_MODE);

if (localStorage.getItem('dc_bgm') === '1' && !BGM.playing) {
  try { BGM.start(); } catch (e) {}
}

function syncUI() {
  if (BGM.playing) {
    bgmBtn.textContent = '🎵 MÚSICA TEMA: ON';
    bgmBtn.classList.add('on');
  } else {
    bgmBtn.textContent = '🎵 MÚSICA TEMA: OFF';
    bgmBtn.classList.remove('on');
  }
  const sfxOn = localStorage.getItem('dc_sfx') === '1';
  sfxBtn.textContent = sfxOn ? '🔊 SFX: ON' : '🔇 SFX: OFF';
  sfxBtn.classList.toggle('sfx-on', sfxOn);
}

function toggleBgm() {
  if (BGM.playing) {
    BGM.stop(); localStorage.setItem('dc_bgm', '0');
  } else {
    BGM.setMode(TARGET_MODE); BGM.start(); localStorage.setItem('dc_bgm', '1');
  }
  syncUI();
}

function setVol(val) {
  localStorage.setItem('dc_bgm_vol', val);
  BGM.setVolume(parseInt(val, 10) / 100);
}

function toggleSfx() {
  const cur = localStorage.getItem('dc_sfx') === '1';
  localStorage.setItem('dc_sfx', cur ? '0' : '1');
  syncUI();
}

syncUI();
</script>
</body></html>"""

def render_audio_bar():
    ss = st.session_state
    state = ss.state
    if state == 'menu':
        mode, label = 'menu', '🎼 TEMA: PORTÃO DAS SOMBRAS'
    elif state == 'victory':
        mode, label = 'victory', '🎼 TEMA: COROA DO REI ETERNO'
    elif state == 'player_dead':
        mode, label = 'menu', '🎼 TEMA: RÉQUIEM'
    elif ss.enemy and (ss.enemy.get("is_boss") or ss.enemy.get("phase2")):
        mode, label = 'boss', '🔥 TEMA DE CHEFE (156 BPM)'
    else:
        mode, label = 'battle', '⚔️ TEMA DE BATALHA (138 BPM)'

    html = BGM_BAR_HTML.replace("__BGM_MODE__", mode).replace("__MODE_LABEL__", label)
    components.html(html, height=52, scrolling=False)

# === FIM DA PARTE 1/3 ===

# ============================================================
# CENÁRIOS EXTERNOS ASSOMBRADOS NAS LATERAIS (SOMENTE NOS NÍVEIS)
# ============================================================
def _build_left_side_svg(floor: int, t: dict) -> str:
    # Estrelas (andares 1-2) ou cinzas/brasas sombrias (andares 3-5)
    star_col = "#d7e3ff" if floor <= 2 else ("#ff6b81" if floor >= 4 else "#b894ff")
    stars_coords = [(42, 68, 1.4), (96, 44, 1.8), (155, 86, 1.2), (240, 58, 1.6),
                    (310, 92, 1.3), (74, 152, 1.1), (288, 165, 1.5), (195, 130, 1.2)]
    stars_svg = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{star_col}" opacity="0.65"/>'
        for x, y, r in stars_coords
    )

    # Lua normal (andares 1-4) ou Eclipse Total sangrento (andar 5)
    if t["eclipse"]:
        moon_svg = (
            f'<g class="moon-glow">'
            f'<circle cx="155" cy="215" r="96" fill="url(#moon-halo-l)"/>'
            f'<circle cx="155" cy="215" r="64" fill="#ff0a37"/>'
            f'<circle cx="155" cy="215" r="56" fill="#050106" stroke="#ff5c7a" stroke-width="2.5"/>'
            f'<path d="M155,112 L159,152 M155,278 L151,318 M54,215 L92,211 M218,215 L258,219" '
            f'stroke="#ff1e42" stroke-width="2" opacity="0.65"/>'
            f'</g>'
        )
    else:
        moon_svg = (
            f'<g class="moon-glow">'
            f'<circle cx="155" cy="215" r="102" fill="url(#moon-halo-l)"/>'
            f'<circle cx="155" cy="215" r="60" fill="url(#moon-body-l)"/>'
            f'<circle cx="136" cy="198" r="11" fill="#000" opacity="0.12"/>'
            f'<circle cx="174" cy="226" r="16" fill="#000" opacity="0.10"/>'
            f'<circle cx="148" cy="244" r="8" fill="#000" opacity="0.13"/>'
            f'</g>'
        )

    # Relâmpagos a partir do Andar 3
    bolt_svg = ""
    if t["lightning"]:
        bolt_svg = (
            f'<g class="bolt-flash">'
            f'<rect x="0" y="0" width="360" height="900" fill="{t["bolt_color"]}" opacity="0.16"/>'
            f'<polyline points="235,0 212,92 238,108 195,226 218,242 178,360" '
            f'fill="none" stroke="{t["bolt_color"]}" stroke-width="3.2" stroke-linejoin="round"/>'
            f'<polyline points="212,92 184,148" fill="none" stroke="{t["bolt_color"]}" stroke-width="1.6"/>'
            f'</g>'
        )

    # Nuvens sombrias passando pela lua
    clouds_svg = (
        f'<g class="cloud-a" opacity="0.82">'
        f'<path d="M-40,192 Q15,152 72,174 Q118,140 176,172 Q226,158 258,196 Q204,212 126,208 Q36,214 -40,192 Z" fill="{t["cloud_color"]}"/>'
        f'</g>'
        f'<g class="cloud-b" opacity="0.72">'
        f'<path d="M-20,272 Q42,232 108,254 Q165,222 224,258 Q276,246 310,282 Q232,298 134,292 Q32,296 -20,272 Z" fill="{t["cloud_color"]}"/>'
        f'</g>'
        f'<g class="cloud-c" opacity="0.58">'
        f'<path d="M-50,355 Q20,322 86,342 Q144,316 205,346 Q256,336 286,368 Q190,382 88,376 Q8,380 -50,355 Z" fill="{t["cloud_color"]}"/>'
        f'</g>'
    )

    # Silhueta distante de torre gótica + galhos secos na base esquerda
    base_sil = (
        f'<path d="M0,700 L48,660 L56,570 L68,530 L80,570 L88,655 L145,690 L220,735 L360,790 L360,900 L0,900 Z" '
        f'fill="{t["mountain_near"]}"/>'
        f'<path d="M18,745 L24,635 M24,685 L52,658 M24,660 L4,625 M295,820 L282,730 M286,765 L316,742" '
        f'stroke="{t["tree_color"]}" stroke-width="5" stroke-linecap="round"/>'
    )

    return (
        f'<svg viewBox="0 0 360 900" preserveAspectRatio="xMidYMid slice" class="side-svg">'
        f'<defs>'
        f'<linearGradient id="sky-l" x1="0%" y1="0%" x2="0%" y2="100%">'
        f'<stop offset="0%" stop-color="{t["sky_top"]}"/>'
        f'<stop offset="55%" stop-color="{t["sky_mid"]}"/>'
        f'<stop offset="100%" stop-color="{t["sky_bot"]}"/>'
        f'</linearGradient>'
        f'<radialGradient id="moon-body-l" cx="35%" cy="35%" r="65%">'
        f'<stop offset="0%" stop-color="{t["moon_core"]}"/>'
        f'<stop offset="100%" stop-color="{t["moon_edge"]}"/>'
        f'</radialGradient>'
        f'<radialGradient id="moon-halo-l" cx="50%" cy="50%" r="50%">'
        f'<stop offset="0%" stop-color="{t["moon_glow"]}"/>'
        f'<stop offset="100%" stop-color="rgba(0,0,0,0)"/>'
        f'</radialGradient>'
        f'<linearGradient id="fog-l" x1="0%" y1="0%" x2="0%" y2="100%">'
        f'<stop offset="0%" stop-color="rgba(0,0,0,0)"/>'
        f'<stop offset="55%" stop-color="{t["fog_color"]}"/>'
        f'<stop offset="100%" stop-color="rgba(5,3,8,0.92)"/>'
        f'</linearGradient>'
        f'</defs>'
        f'<rect width="360" height="900" fill="url(#sky-l)"/>'
        f'{stars_svg}{moon_svg}{bolt_svg}{clouds_svg}{base_sil}'
        f'<rect class="fog-layer" x="-30" y="610" width="420" height="290" fill="url(#fog-l)"/>'
        f'</svg>'
    )


def _build_right_side_svg(floor: int, t: dict) -> str:
    # Relâmpagos no topo da montanha a partir do Andar 3
    bolt_svg = ""
    if t["lightning"]:
        bolt_svg = (
            f'<g class="bolt-flash" style="animation-delay:1.8s">'
            f'<rect x="0" y="0" width="360" height="900" fill="{t["bolt_color"]}" opacity="0.14"/>'
            f'<polyline points="175,0 198,84 176,102 214,218 196,232 225,335" '
            f'fill="none" stroke="{t["bolt_color"]}" stroke-width="2.8" stroke-linejoin="round"/>'
            f'</g>'
        )

    # Corvos voando no topo da montanha (mais corvos e mais rápidos a cada andar)
    crow_specs = [
        ("crow-a", 150, 0.0, 1.05),
        ("crow-b", 198, -2.4, 0.85),
        ("crow-a", 242, -5.1, 0.92),
        ("crow-b", 122, -6.8, 0.78),
        ("crow-a", 285, -3.3, 0.88),
        ("crow-b", 174, -8.2, 0.96),
        ("crow-a", 218, -1.6, 0.80),
    ]
    crows_svg = ""
    for cls, cy, delay, sc in crow_specs[:t["crow_count"]]:
        eye_dot = '<circle cx="-11" cy="2" r="1.4" fill="#ff1e42"/>' if t["crow_eyes"] else ""
        crows_svg += (
            f'<g class="{cls}" style="animation-delay:{delay}s">'
            f'<g transform="translate(0,{cy}) scale({sc})">'
            f'<g class="crow-wing">'
            f'<path d="M-16,4 Q-8,-8 0,2 Q8,-8 16,4 Q8,-1 0,6 Q-8,-1 -16,4 Z" fill="#040207" stroke="#28182e" stroke-width="0.8"/>'
            f'{eye_dot}'
            f'</g></g></g>'
        )

    # Montanha recortada + floresta densa de pinheiros sombrios
    mountains_svg = (
        f'<path d="M0,560 L75,415 L140,468 L228,310 L308,430 L360,368 L360,900 L0,900 Z" fill="{t["mountain_far"]}"/>'
        f'<path d="M0,625 L55,548 L112,592 L196,422 L272,535 L330,478 L360,520 L360,900 L0,900 Z" fill="{t["mountain_near"]}"/>'
    )

    trees = [
        (22, 650, 1.0), (58, 615, 1.15), (96, 640, 0.95), (138, 565, 1.25),
        (178, 530, 1.35), (222, 575, 1.20), (264, 595, 1.10), (305, 560, 1.30), (344, 600, 1.15),
        (40, 740, 1.35), (105, 720, 1.45), (170, 710, 1.50), (240, 725, 1.40), (312, 715, 1.45),
    ]
    forest_svg = ""
    for tx, ty, sc in trees:
        forest_svg += (
            f'<g transform="translate({tx},{ty}) scale({sc})">'
            f'<polygon points="0,-58 -22,-10 -10,-12 -28,28 -12,26 -32,70 32,70 12,26 28,28 10,-12 22,-10" '
            f'fill="{t["tree_color"]}"/>'
            f'</g>'
        )

    # Olhos brilhando dentro da floresta nos andares mais altos
    eye_spots = [
        (68, 728), (208, 695), (288, 742), (132, 780),
        (252, 805), (92, 835), (318, 815), (176, 845),
    ]
    eye_col = "#c77dff" if floor == 2 else ("#ff1e42" if floor != 4 else "#ff9100")
    eyes_svg = ""
    for idx, (ex, ey) in enumerate(eye_spots[:t["forest_eyes"]]):
        eyes_svg += (
            f'<g class="forest-eye" style="animation-delay:{idx * 0.7:.1f}s">'
            f'<circle cx="{ex}" cy="{ey}" r="2.2" fill="{eye_col}"/>'
            f'<circle cx="{ex + 8}" cy="{ey}" r="2.2" fill="{eye_col}"/>'
            f'</g>'
        )

    return (
        f'<svg viewBox="0 0 360 900" preserveAspectRatio="xMidYMid slice" class="side-svg">'
        f'<defs>'
        f'<linearGradient id="sky-r" x1="0%" y1="0%" x2="0%" y2="100%">'
        f'<stop offset="0%" stop-color="{t["sky_top"]}"/>'
        f'<stop offset="55%" stop-color="{t["sky_mid"]}"/>'
        f'<stop offset="100%" stop-color="{t["sky_bot"]}"/>'
        f'</linearGradient>'
        f'<linearGradient id="fog-r" x1="0%" y1="0%" x2="0%" y2="100%">'
        f'<stop offset="0%" stop-color="rgba(0,0,0,0)"/>'
        f'<stop offset="52%" stop-color="{t["fog_color"]}"/>'
        f'<stop offset="100%" stop-color="rgba(5,3,8,0.94)"/>'
        f'</linearGradient>'
        f'</defs>'
        f'<rect width="360" height="900" fill="url(#sky-r)"/>'
        f'<g class="cloud-b" opacity="0.52">'
        f'<path d="M-30,130 Q45,95 118,118 Q185,88 250,122 Q305,112 340,142 Q220,158 110,150 Q20,154 -30,130 Z" fill="{t["cloud_color"]}"/>'
        f'</g>'
        f'{bolt_svg}{mountains_svg}{forest_svg}{eyes_svg}{crows_svg}'
        f'<rect class="fog-layer" x="-30" y="640" width="420" height="260" fill="url(#fog-r)"/>'
        f'</svg>'
    )


def render_side_scenery(floor: int):
    """Renderiza o exterior assombrado do castelo nas laterais (somente durante os níveis)."""
    fl = max(1, min(5, floor))
    t = FLOOR_THEMES[fl]
    vars_style = (
        f'--cloud-spd:{t["cloud_speed"]};'
        f'--bolt-spd:{t["bolt_speed"]};'
        f'--crow-spd:{t["crow_speed"]};'
    )
    left_svg = _build_left_side_svg(fl, t)
    right_svg = _build_right_side_svg(fl, t)
    st.markdown(
        f'<div class="castle-side-scene castle-side-left" style="{vars_style}">{left_svg}</div>'
        f'<div class="castle-side-scene castle-side-right" style="{vars_style}">{right_svg}</div>',
        unsafe_allow_html=True,
    )


# ============================================================
# HELPERS DE ENGINE
# ============================================================
def log(msg: str, kind: str = ""):
    ts = time.strftime('%H:%M')
    st.session_state.log.insert(0, {"t": ts, "msg": msg, "kind": kind})
    if len(st.session_state.log) > 35:
        st.session_state.log.pop()

def reset_to_menu():
    keep_name = st.session_state.get("player_name", "")
    st.session_state.clear()
    init_state()
    st.session_state.player_name = keep_name

def has_relic(relic_id: str) -> bool:
    return any(r["id"] == relic_id for r in st.session_state.get("relics", []))

def add_overdrive(amount: int):
    ss = st.session_state
    mult = 1.5 if has_relic("foco_ki") else 1.0
    ss.overdrive = min(100, ss.overdrive + int(amount * mult))

def total_atk() -> int:
    return st.session_state.weapon["atk"] + st.session_state.bonus_atk

def total_def() -> int:
    return st.session_state.armor["def"] + st.session_state.bonus_def

def calc_adjusted_hits(hits: int, hero_class: str) -> float:
    weight = CLASSES[hero_class]["rank_weight"]
    return round(hits * weight, 1)

def record_finished_run(result: str):
    ss = st.session_state
    if ss.get("run_recorded"):
        return
    ss.run_recorded = True
    adj = calc_adjusted_hits(ss.hits_used, ss.hero_class)
    save_run(
        player_name=ss.player_name,
        hero_class=ss.hero_class,
        result=result,
        floor_reached=min(ss.floor, 5),
        hits_used=ss.hits_used,
        adjusted_hits=adj,
        total_kills=ss.total_kills,
        gold_earned=ss.gold_earned,
        relics_count=len(ss.relics),
    )

def roll_enemy_intent(enemy: dict) -> dict:
    if enemy.get("phase2"):
        pool = [
            {"type": "heavy",  "label": "💢 GOLPE CARREGADO (1.75x) — Use Parry!", "mult": 1.75, "cls": "intent-danger"},
            {"type": "bleed",  "label": "🩸 CORTE SANGRENTO (Aplica Sangramento)", "mult": 1.05, "cls": "intent-status"},
            {"type": "attack", "label": "⚔️ Investida Brutal (1.15x)",             "mult": 1.15, "cls": "intent-normal"},
        ]
        weights = [45, 30, 25]
    elif enemy.get("is_boss"):
        pool = [
            {"type": "attack", "label": "⚔️ Ataque Pesado",                        "mult": 1.05, "cls": "intent-normal"},
            {"type": "heavy",  "label": "💢 GOLPE CARREGADO (1.75x) — Use Parry!", "mult": 1.75, "cls": "intent-danger"},
            {"type": "bleed",  "label": "🩸 Garra Sanguinária (Sangramento)",      "mult": 0.95, "cls": "intent-status"},
            {"type": "defend", "label": "🛡️ Postura Guardiã (+Escudo)",            "mult": 0.70, "cls": "intent-def"},
        ]
        weights = [35, 30, 20, 15]
    else:
        pool = [
            {"type": "attack", "label": "⚔️ Ataque Direto",                        "mult": 1.0,  "cls": "intent-normal"},
            {"type": "heavy",  "label": "💢 GOLPE CARREGADO (1.75x) — Use Parry!", "mult": 1.75, "cls": "intent-danger"},
            {"type": "bleed",  "label": "🩸 Ataque Cortante (Sangramento)",        "mult": 0.85, "cls": "intent-status"},
            {"type": "defend", "label": "🛡️ Guarda Fechada (+Escudo)",             "mult": 0.65, "cls": "intent-def"},
        ]
        weights = [45, 25, 15, 15]
    return random.choices(pool, weights=weights, k=1)[0]

def spawn_enemy(floor: int, is_boss: bool = False):
    tier = min(floor, 5)
    if is_boss:
        name, base_hp, base_atk, icon, max_posture = BOSSES[tier]
        en = {
            "name": f"{icon} {name}", "hp": base_hp, "max_hp": base_hp,
            "atk": base_atk, "stunned": False, "sprite": icon,
            "is_boss": True, "phase2": False,
            "posture": max_posture, "max_posture": max_posture,
            "status": {"bleed": 0, "burn": 0, "poison": 0, "vulnerable": 0, "shield": 0},
        }
    else:
        name, base_hp, base_atk, icon = random.choice(ENEMIES[tier])
        scale = 1 + (floor - 1) * 0.22
        hp = int(base_hp * scale)
        atk = int(base_atk * scale)
        max_posture = 3 if floor < 4 else 4
        en = {
            "name": f"{icon} {name}", "hp": hp, "max_hp": hp,
            "atk": atk, "stunned": False, "sprite": icon,
            "is_boss": False, "phase2": False,
            "posture": max_posture, "max_posture": max_posture,
            "status": {"bleed": 0, "burn": 0, "poison": 0, "vulnerable": 0, "shield": 0},
        }
    en["intent"] = roll_enemy_intent(en)
    return en

def offer_relic_choices():
    ss = st.session_state
    owned = {r["id"] for r in ss.relics}
    available = [r for r in RELICS_POOL if r["id"] not in owned]
    if available:
        ss.pending_relic_choices = random.sample(available, min(3, len(available)))

def generate_market():
    weapons = MARKET_POOL["weapon"]
    armors  = MARKET_POOL["armor"]
    floor   = st.session_state.floor
    w_w = [35, 30, 22, 9, 4] if floor >= 3 else [55, 30, 15, 0, 0]
    a_w = [45, 30, 18, 7]    if floor >= 3 else [65, 25, 10, 0]

    def pick(pool, weights):
        total = sum(weights[:len(pool)])
        r = random.randint(1, total); cum = 0
        for item, w in zip(pool, weights):
            cum += w
            if r <= cum:
                return dict(item)
        return dict(pool[-1])

    return [pick(weapons, w_w), pick(armors, a_w)]

def render_bar(pct, kind="hp"):
    pct = max(0.0, min(1.0, pct))
    return f'<div class="bar-wrap"><div class="bar-fill-{kind}" style="width:{pct*100:.1f}%"></div></div>'

def rarity_color(r):
    return RARITY_COLORS.get(r, "#e6d6c3")

def build_stat_bars(stats: dict) -> str:
    icons = {"força": "⚔️", "agilidade": "💨", "magia": "🔮"}
    html = ""
    for stat_name, val in stats.items():
        pct = int(val / 5 * 100)
        html += (
            f'<div class="cs-stat-row">'
            f'<span class="cs-stat-label">{icons.get(stat_name,"")} {stat_name}</span>'
            f'<div class="cs-stat-bar-bg"><div class="cs-stat-bar-fill" style="width:{pct}%"></div></div></div>'
        )
    return html


# ============================================================
# INIT STATE
# ============================================================
def init_state():
    defaults = {
        'game_active': False, 'hero_class': None, 'player_name': '',
        'hits_used': 0, 'run_recorded': False,
        'hp': 100, 'max_hp': 100, 'mana': 50, 'max_mana': 50, 'gold': 120,
        'overdrive': 0, 'bonus_atk': 0, 'bonus_def': 0,
        'relics': [], 'pending_relic_choices': [], 'active_event': None,
        'hero_status': {'bleed': 0, 'guard_counter': False, 'free_skill': False, 'next_crit': False},
        'log': [{"t": "??:??", "msg": "O castelo aguarda...", "kind": ""}],
        'enemy': None, 'weapon': None, 'armor': None,
        'floor': 1, 'kills': 0, 'kills_needed': 3,
        'inventory': [], 'state': 'menu', 'market_stock': [],
        'total_kills': 0, 'gold_earned': 0,
        'arena_anim': ANIM_NONE, 'arena_dmg_hero': None, 'arena_dmg_enemy': None,
        'arena_dmg_kind': '', 'arena_impact': False, 'arena_vfx': '',
        'arena_sfx': '', 'arena_sfx2': '', 'arena_jp_sfx': '',
        'arena_callout': '', 'arena_cutin': None,
        'arena_prev_hero_hp': None, 'arena_prev_enemy_hp': None,
        'dying_enemy': None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

def start_game(role: str, player_name: str):
    c = CLASSES[role]
    clean_name = (player_name or "").strip()[:22] or "Lutador Anônimo"
    st.session_state.update({
        'game_active': True, 'hero_class': role, 'player_name': clean_name,
        'hits_used': 0, 'run_recorded': False,
        'hp': c['hp'], 'max_hp': c['hp'],
        'mana': c['mana'], 'max_mana': c['mana'],
        'gold': 120, 'overdrive': 0, 'bonus_atk': 0, 'bonus_def': 0,
        'relics': [], 'pending_relic_choices': [], 'active_event': None,
        'hero_status': {'bleed': 0, 'guard_counter': False, 'free_skill': False, 'next_crit': False},
        'weapon': dict(c['weapon']), 'armor': dict(c['armor']),
        'state': 'playing', 'floor': 1, 'kills': 0, 'kills_needed': 3,
        'inventory': [], 'market_stock': [], 'total_kills': 0, 'gold_earned': 120,
        'enemy': None, 'arena_anim': ANIM_NONE, 'arena_dmg_hero': None,
        'arena_dmg_enemy': None, 'arena_dmg_kind': '', 'arena_impact': False,
        'arena_vfx': '', 'arena_sfx': '', 'arena_sfx2': '', 'arena_jp_sfx': '',
        'arena_callout': '', 'arena_cutin': None,
        'arena_prev_hero_hp': None, 'arena_prev_enemy_hp': None, 'dying_enemy': None,
        'log': [{"t": time.strftime('%H:%M'), "msg": f"⚔️ {clean_name} ({role}) entra no Castelo das Sombras...", "kind": "level"}],
    })
    st.rerun()


# ============================================================
# MOTOR DE COMBATE TÁTICO (CONTABILIZANDO GOLPES PRO RANKING)
# ============================================================
def _apply_posture_damage(en: dict, amount: int) -> bool:
    if amount <= 0 or en.get("stunned"):
        return False
    en["posture"] = max(0, en["posture"] - amount)
    if en["posture"] == 0:
        en["stunned"] = True
        en["status"]["vulnerable"] = 2
        st.session_state.arena_impact = True
        st.session_state.arena_callout = "BREAK!!"
        st.session_state.arena_jp_sfx = "バキッ!!"
        if st.session_state.arena_sfx not in ("ult", "parry"):
            st.session_state.arena_sfx = "crit"
        log(f"💥 QUEBRA DE POSTURA! {en['name']} está ATORDOADO e VULNERÁVEL (+40% dano)!", "ult")
        return True
    return False

def _check_boss_phase2(en: dict):
    if en.get("is_boss") and not en.get("phase2") and 0 < en["hp"] <= en["max_hp"] * 0.5:
        en["phase2"] = True
        en["atk"] = int(en["atk"] * 1.25)
        en["posture"] = en["max_posture"]
        en["status"]["bleed"] = max(0, en["status"]["bleed"] - 1)
        st.session_state.arena_impact = True
        st.session_state.arena_sfx2 = "ult"
        st.session_state.arena_jp_sfx = "ドォン!!"
        st.session_state.arena_cutin = ("FASE 2: DESPERTAR!", "狂気 · AURA LIBERADA", "#ff1e42")
        log(f"🔥 {en['name']} entrou em FASE 2! Ataque aumentado e aura enfurecida!", "crit")

def _handle_enemy_death(en: dict, total_dmg: int, dmg_kind: str):
    ss = st.session_state
    gold_mult = 2.0 if en.get("is_boss") else 1.0
    gold_gain = int((45 + ss.floor * 14 + random.randint(0, 20)) * gold_mult)
    ss.gold        += gold_gain
    ss.gold_earned += gold_gain
    ss.kills       += 1
    ss.total_kills += 1
    log(f"💀 {en['name']} derrotado! +{gold_gain}G", "loot")

    if has_relic("presa_vampiro"):
        heal = int(ss.max_hp * 0.15)
        ss.hp = min(ss.max_hp, ss.hp + heal)
        log(f"🦇 Presa do Vampiro recuperou +{heal} HP!", "level")

    drop_chance = 0.85 if en.get("is_boss") else (0.22 + ss.floor * 0.03)
    if random.random() < drop_chance:
        dropped = random.choice(generate_market())
        dropped["price"] = 0
        ss.inventory.append(dropped)
        log(f"🎁 Item largado: {dropped['name']}!", "loot")

    ss.arena_anim      = ANIM_ENEMY_DEATH
    ss.arena_impact    = True
    ss.arena_callout   = "FINISH!!"
    ss.arena_jp_sfx    = "ドォォン!!"
    ss.arena_sfx2      = "finish"
    ss.arena_dmg_enemy = total_dmg if total_dmg > 0 else None
    ss.arena_dmg_kind  = dmg_kind
    ss.arena_dmg_hero  = None
    ss['dying_enemy']  = dict(en)
    ss.enemy           = None
    ss.hero_status['bleed'] = 0

    if ss.kills >= ss.kills_needed:
        ss.floor       += 1
        ss.kills        = 0
        ss.kills_needed = 3 if ss.floor <= 2 else 4
        ss.market_stock = []
        if ss.floor > 5:
            ss.state = 'victory'
            record_finished_run('victory')
            log("👑 Você conquistou o Trono do Rei Eterno! Pontuação registrada no Ranking.", "ult")
        else:
            log(f"🌟 ANDAR {ss.floor} desbloqueado! Escolha sua Relíquia.", "level")
            offer_relic_choices()

def _calc_hero_damage(base_dmg: float, en: dict, force_crit: bool = False) -> tuple[int, bool]:
    ss = st.session_state
    dmg = base_dmg

    if ss.hero_class == "Berserker" and (ss.hp / ss.max_hp) < 0.25:
        dmg *= 1.85
        log("🔥 FÚRIA BERSERKER ativa (+85% dano)!", "crit")

    if has_relic("lamina_sedenta"):
        dmg *= 1.30

    if en["status"]["vulnerable"] > 0:
        dmg *= (1.65 if has_relic("quebrador") else 1.40)

    if en["status"]["shield"] > 0:
        dmg *= 0.65

    crit_chance = 0.10 + (0.20 if has_relic("olho_carmesim") else 0.0)
    is_crit = force_crit or ss.hero_status.get("next_crit", False) or (random.random() < crit_chance)
    if ss.hero_status.get("next_crit"):
        ss.hero_status["next_crit"] = False
    if is_crit:
        dmg *= 1.6
        ss.arena_impact = True
        if ss.arena_sfx not in ("ult", "parry"):
            ss.arena_sfx = "crit"
        if not ss.arena_jp_sfx:
            ss.arena_jp_sfx = "バキッ!!"
        if not ss.arena_callout:
            ss.arena_callout = "CRIT!!"
        log("💥 ACERTO CRÍTICO!", "crit")

    return max(1, int(dmg)), is_crit

def execute_turn(action: str):
    ss = st.session_state
    en = ss.enemy
    if not en:
        return

    c = CLASSES[ss.hero_class]

    if action == "skill":
        cost = 0 if ss.hero_status.get("free_skill") else c["skill_cost"]
        if ss.mana < cost:
            st.warning(f"Mana insuficiente! Precisa de {cost} Mana.")
            return
    elif action == "ultimate":
        if ss.overdrive < 100:
            st.warning("Barra de Despertar ainda não atingiu 100%!")
            return

    ss.hits_used += 1

    ss.arena_prev_hero_hp  = ss.hp
    ss.arena_prev_enemy_hp = en["hp"]
    ss.arena_impact  = False
    ss.arena_vfx     = ""
    ss.arena_sfx     = ""
    ss.arena_sfx2    = ""
    ss.arena_jp_sfx  = ""
    ss.arena_callout = ""
    ss.arena_cutin   = None

    base_atk = total_atk()
    is_rare = ss.weapon.get('rarity') in ('raro', 'lendário')

    dealt_dmg = 0
    dmg_kind = "dmg-enemy"
    hero_anim = ANIM_HERO_ATTACK
    defending = False
    turn_dmg_reduction = 0.0

    # ── 1. AÇÃO DO JOGADOR ──
    if action == "attack":
        ss.arena_sfx = "slash"
        ss.arena_vfx = "slash"
        ss.arena_jp_sfx = "ザンッ!"
        raw = base_atk + random.randint(4, 13)
        dealt_dmg, is_crit = _calc_hero_damage(raw, en)
        en["hp"] -= dealt_dmg
        add_overdrive(22)
        ss.mana = min(ss.max_mana, ss.mana + 10)
        if has_relic("lamina_sedenta"):
            ss.hp = max(1, ss.hp - max(1, int(ss.max_hp * 0.04)))

        log(f"⚔️ Ataque causou {dealt_dmg} de dano em {en['name']}.", "crit" if is_crit else "")
        _apply_posture_damage(en, 1)

        if has_relic("lamina_toxica") and random.random() < 0.35:
            st_pick = random.choice(["bleed", "poison"])
            en["status"][st_pick] += 2
            log(f"☠️ Lâmina Tóxica aplicou {'Sangramento' if st_pick == 'bleed' else 'Veneno'}!", "magic")

        if ss.hero_class == "Assassino" and random.random() < 0.20 and not en["stunned"]:
            en["stunned"] = True
            ss.arena_callout = "STUN!!"
            ss.arena_sfx = "crit"
            log("⚡ Golpe preciso atordoou o inimigo!", "crit")
            hero_anim = ANIM_ENEMY_STUN

    elif action == "skill":
        cost = 0 if ss.hero_status.get("free_skill") else c["skill_cost"]
        ss.mana -= cost
        if ss.hero_status.get("free_skill"):
            ss.hero_status["free_skill"] = False
            log("🌌 Domínio do Vazio: Técnica conjurada sem custo de mana!", "magic")

        casts = 2 if (has_relic("eco_arcano") and random.random() < 0.30) else 1
        if casts == 2:
            ss.arena_callout = "DOUBLE!!"
            log("🔮 ECO ARCANO! Técnica ativada DUAS vezes!", "ult")

        posture_bonus = 1 if has_relic("quebrador") else 0

        for _ in range(casts):
            if en["hp"] <= 0:
                break
            if ss.hero_class == "Guerreiro":
                ss.arena_sfx = "crit"; ss.arena_vfx = "slash"; ss.arena_jp_sfx = "ガキン!!"
                raw = base_atk * 1.15 + random.randint(6, 14)
                d, _ = _calc_hero_damage(raw, en)
                en["hp"] -= d; dealt_dmg += d
                turn_dmg_reduction = 0.30
                _apply_posture_damage(en, 2 + posture_bonus)
                hero_anim = ANIM_HERO_BLOCK
                log(f"🛡️ Golpe Escudado causou {d} de dano e abalou a guarda!", "magic")

            elif ss.hero_class == "Mago":
                ss.arena_sfx = "magic"; ss.arena_vfx = "magic"; ss.arena_jp_sfx = "ズォォン!!"
                raw = base_atk + 28 + random.randint(6, 16)
                if is_rare:
                    raw *= 1.7
                d, _ = _calc_hero_damage(raw, en)
                en["hp"] -= d; dealt_dmg += d
                en["status"]["burn"] += 2
                _apply_posture_damage(en, 1 + posture_bonus)
                hero_anim = ANIM_HERO_MAGIC
                dmg_kind = "dmg-magic"
                log(f"🔥 Chama Arcana causou {d} de dano mágico + Queimadura!", "magic")

            elif ss.hero_class == "Berserker":
                ss.arena_sfx = "crit"; ss.arena_vfx = "slash"; ss.arena_jp_sfx = "ゴキッ!!"
                hp_cost = max(2, int(ss.hp * 0.06))
                ss.hp = max(1, ss.hp - hp_cost)
                raw = base_atk * 1.55 + random.randint(8, 18)
                d, _ = _calc_hero_damage(raw, en)
                en["hp"] -= d; dealt_dmg += d
                en["status"]["bleed"] += 3
                _apply_posture_damage(en, 1 + posture_bonus)
                add_overdrive(15)
                hero_anim = ANIM_HERO_FURY
                log(f"🩸 Corte Sangrento (-{hp_cost} HP) causou {d} de dano + Sangramento!", "crit")

            elif ss.hero_class == "Assassino":
                ss.arena_sfx = "slash"; ss.arena_vfx = "slash"; ss.arena_jp_sfx = "シュッ!!"
                has_debuff = any(en["status"][k] > 0 for k in ("bleed", "burn", "poison", "vulnerable")) or en["stunned"]
                raw = base_atk * 1.25 + random.randint(5, 14)
                d, _ = _calc_hero_damage(raw, en, force_crit=has_debuff)
                en["hp"] -= d; dealt_dmg += d
                en["status"]["poison"] += 3
                _apply_posture_damage(en, 1 + posture_bonus)
                hero_anim = ANIM_HERO_ATTACK
                log(f"☠️ Lâmina Sombria causou {d} de dano + Veneno!", "magic")
        add_overdrive(20)

    elif action == "defend":
        defending = True
        turn_dmg_reduction = 0.60
        ss.mana = min(ss.max_mana, ss.mana + 15)
        add_overdrive(25)
        ss.arena_sfx = "block"
        hero_anim = ANIM_HERO_BLOCK
        log("🛡️ Postura Defensiva! (-60% dano, +15 Mana, pronto para Parry)", "magic")

    elif action == "ultimate":
        ss.overdrive = 0
        ss.arena_impact = True
        ss.arena_vfx = "ult"
        ss.arena_sfx = "ult"
        ss.arena_jp_sfx = "ドォォン!!"
        ss.arena_cutin = (c["ult_name"].upper(), f"{c['ult_jp']} · DESPERTAR {ss.hero_class.upper()}", c["color"])

        if ss.hero_class == "Guerreiro":
            raw = base_atk * 1.9 + 25
            dealt_dmg, _ = _calc_hero_damage(raw, en, force_crit=True)
            en["hp"] -= dealt_dmg
            heal = int(ss.max_hp * 0.30)
            ss.hp = min(ss.max_hp, ss.hp + heal)
            ss.hero_status["guard_counter"] = True
            _apply_posture_damage(en, 3)
            hero_anim = ANIM_HERO_BLOCK
            log(f"⚡ BASTIÃO ABSOLUTO! {dealt_dmg} de dano, +{heal} HP e contra-ataque absoluto armado!", "ult")

        elif ss.hero_class == "Mago":
            raw = (base_atk + 55) * (1.5 if is_rare else 1.2)
            en["status"]["shield"] = 0
            dealt_dmg, _ = _calc_hero_damage(raw, en, force_crit=True)
            en["hp"] -= dealt_dmg
            en["status"]["burn"] += 3
            ss.hero_status["free_skill"] = True
            _apply_posture_damage(en, 2)
            hero_anim = ANIM_HERO_MAGIC
            dmg_kind = "dmg-magic"
            log(f"🌌 DOMÍNIO DO VAZIO! {dealt_dmg} de dano arcano devastador + próxima Técnica grátis!", "ult")

        elif ss.hero_class == "Berserker":
            missing_pct = (ss.max_hp - ss.hp) / ss.max_hp
            raw = (base_atk * 2.1 + 20) * (1 + missing_pct * 1.1)
            dealt_dmg, _ = _calc_hero_damage(raw, en, force_crit=True)
            en["hp"] -= dealt_dmg
            lifesteal = max(10, int(dealt_dmg * 0.35))
            ss.hp = min(ss.max_hp, ss.hp + lifesteal)
            _apply_posture_damage(en, 2)
            hero_anim = ANIM_HERO_FURY
            log(f"🔥 FÚRIA CARMESIM! {dealt_dmg} de dano brutal e +{lifesteal} HP drenados!", "ult")

        elif ss.hero_class == "Assassino":
            total_u = 0
            for _ in range(3):
                d, _ = _calc_hero_damage(base_atk * 0.95 + 8, en)
                en["hp"] -= d; total_u += d
            dealt_dmg = total_u
            en["status"]["bleed"] += 3
            en["stunned"] = True
            hero_anim = ANIM_HERO_ATTACK
            log(f"🗡️ CORTE DAS MIL SOMBRAS! 3 golpes = {dealt_dmg} de dano + Sangramento + STUN!", "ult")

    # ── 2. CHECK BOSS FASE 2 OU MORTE ──
    _check_boss_phase2(en)
    if en["hp"] <= 0:
        _handle_enemy_death(en, dealt_dmg, dmg_kind)
        st.rerun()
        return

    # ── 3. STATUS NEGATIVOS DO INIMIGO (DoT) ──
    dot_total = 0
    if en["status"]["bleed"] > 0:
        b_dmg = max(5, int(en["max_hp"] * 0.06))
        en["hp"] -= b_dmg; dot_total += b_dmg; en["status"]["bleed"] -= 1
        log(f"🩸 Sangramento causou {b_dmg} de dano em {en['name']}.", "crit")
    if en["status"]["burn"] > 0:
        f_dmg = max(6, int(base_atk * 0.35))
        en["hp"] -= f_dmg; dot_total += f_dmg; en["status"]["burn"] -= 1
        log(f"🔥 Queimadura causou {f_dmg} de dano (ATK inimigo reduzido).", "magic")
    if en["status"]["poison"] > 0:
        p_dmg = 6 + en["status"]["poison"] * 4
        en["hp"] -= p_dmg; dot_total += p_dmg; en["status"]["poison"] -= 1
        log(f"☠️ Veneno causou {p_dmg} de dano em {en['name']}.", "level")

    _check_boss_phase2(en)
    if en["hp"] <= 0:
        _handle_enemy_death(en, dealt_dmg + dot_total, dmg_kind)
        st.rerun()
        return

    # ── 4. TURNO DO INIMIGO ──
    enemy_dmg_taken_by_hero = None
    final_anim = hero_anim
    intent = en["intent"]

    if en.get("stunned"):
        en["stunned"] = False
        en["posture"] = en["max_posture"]
        log(f"😵 {en['name']} perdeu o turno atordoado e recuperou a guarda.", "")
    else:
        if intent["type"] == "defend":
            en["status"]["shield"] = 2
            log(f"🛡️ {en['name']} assumiu postura defensiva!", "")

        if defending and intent["type"] == "heavy":
            counter = int(base_atk * 1.15)
            en["hp"] -= counter
            dealt_dmg += counter
            add_overdrive(25)
            ss.arena_impact = True
            ss.arena_vfx = "parry"
            ss.arena_sfx = "parry"
            ss.arena_sfx2 = "crit"
            ss.arena_jp_sfx = "キィン!!"
            ss.arena_callout = "PARRY!!"
            ss.arena_cutin = ("PARRY PERFEITO!", "見切り · CONTRA-ATAQUE", "#f5c542")
            _apply_posture_damage(en, 2)
            if has_relic("instinto_sombrio"):
                ss.hero_status["next_crit"] = True
            edmg = max(1, int((en["atk"] * intent["mult"] - total_def()) * 0.15))
            ss.hp -= edmg
            enemy_dmg_taken_by_hero = edmg
            final_anim = ANIM_HERO_BLOCK
            log(f"✨ PARRY PERFEITO! Contra-ataque de {counter} dano (recebeu só {edmg})!", "ult")
            if en["hp"] <= 0:
                _handle_enemy_death(en, dealt_dmg, dmg_kind)
                st.rerun()
                return

        elif ss.hero_status.get("guard_counter"):
            ss.hero_status["guard_counter"] = False
            counter = int(en["atk"] * 1.8)
            en["hp"] -= counter
            dealt_dmg += counter
            ss.arena_impact = True
            ss.arena_vfx = "parry"
            ss.arena_sfx2 = "parry"
            ss.arena_jp_sfx = "キィン!!"
            ss.arena_callout = "COUNTER!!"
            final_anim = ANIM_HERO_BLOCK
            log(f"🛡️ Bastião Absoluto anulou o golpe e devolveu {counter} de dano!", "ult")
            if en["hp"] <= 0:
                _handle_enemy_death(en, dealt_dmg, dmg_kind)
                st.rerun()
                return
        else:
            dodge_chance = (0.28 if ss.hero_class == "Assassino" else 0.0) + (0.12 if has_relic("instinto_sombrio") else 0.0)
            if not defending and random.random() < dodge_chance:
                log("💨 Você esquivou do ataque inimigo!", "level")
                ss.arena_callout = "DODGE!"
                ss.arena_jp_sfx = "ヒュッ!"
                ss.arena_sfx2 = "dodge"
                add_overdrive(15)
                if has_relic("instinto_sombrio"):
                    ss.hero_status["next_crit"] = True
                    log("👁️ Instinto Sombrio: próximo golpe será CRÍTICO!", "ult")
                final_anim = ANIM_HERO_DODGE
            else:
                burn_pen = 0.80 if en["status"]["burn"] > 0 else 1.0
                raw_e = en["atk"] * intent["mult"] * burn_pen
                block_bonus = 0
                if ss.hero_class == "Guerreiro" and random.random() < 0.20:
                    block_bonus = int(raw_e * 0.35)
                    ss.arena_callout = "BLOCK!"
                    ss.arena_sfx2 = "block"
                    log("🛡️ Bloqueio passivo do Guerreiro!", "")
                    final_anim = ANIM_HERO_BLOCK
                elif not defending:
                    final_anim = ANIM_HERO_HIT
                    ss.arena_sfx2 = "hit"
                else:
                    ss.arena_sfx2 = "block"

                mitigated = max(2, int((raw_e - total_def() - block_bonus) * (1.0 - turn_dmg_reduction)))
                ss.hp -= mitigated
                enemy_dmg_taken_by_hero = mitigated
                add_overdrive(12)
                log(f"👹 {en['name']} causou {mitigated} de dano!", "crit")

                if intent["type"] == "bleed" and not defending:
                    ss.hero_status["bleed"] = 2
                    log("🩸 Você está sangrando (2 turnos)!", "crit")

    # ── 5. SANGRAMENTO DO HERÓI & PRÓXIMA INTENÇÃO ──
    if ss.hero_status["bleed"] > 0 and ss.hp > 0:
        hb = max(3, int(ss.max_hp * 0.04))
        ss.hp -= hb
        ss.hero_status["bleed"] -= 1
        log(f"🩸 Sangramento tirou {hb} HP de você.", "crit")

    if en["status"]["vulnerable"] > 0: en["status"]["vulnerable"] -= 1
    if en["status"]["shield"] > 0:     en["status"]["shield"] -= 1
    en["intent"] = roll_enemy_intent(en)

    ss.arena_anim      = final_anim
    ss.arena_dmg_enemy = (dealt_dmg + dot_total) if (dealt_dmg + dot_total) > 0 else None
    ss.arena_dmg_hero  = enemy_dmg_taken_by_hero
    ss.arena_dmg_kind  = dmg_kind

    if ss.hp <= 0:
        ss.hp = 0
        ss.arena_anim = ANIM_HERO_DEATH
        ss.arena_impact = True
        ss.arena_sfx2 = "finish"
        ss.state = 'player_dead'
        record_finished_run('defeat')

    st.rerun()

# === FIM DA PARTE 2/3 ===

# ============================================================
# SPRITES ESTILO BAKI (ANATOMIA EXAGERADA + HACHURAS + VEIAS)
# ============================================================
HERO_SVGS = {
    "Berserker": """
    <svg viewBox="0 0 140 150" class="char-svg">
      <line x1="26" y1="112" x2="118" y2="18" stroke="#4a2816" stroke-width="8" stroke-linecap="round"/>
      <line x1="26" y1="112" x2="118" y2="18" stroke="#050408" stroke-width="2.5"/>
      <path d="M92,10 C122,4 138,26 126,56 L96,42 Z" fill="url(#steel-grad)" stroke="#050408" stroke-width="3.5" stroke-linejoin="round"/>
      <path d="M110,12 C130,20 132,38 126,54 L112,48 Z" fill="#b80020"/>
      <path d="M96,20 L122,36" stroke="#ffffff" stroke-width="2" opacity=".7"/>
      <path d="M40,98 L28,142 L54,142 L62,106 Z" fill="#2b1b18" stroke="#050408" stroke-width="3.5"/>
      <path d="M74,106 L86,142 L110,142 L94,98 Z" fill="#1b100e" stroke="#050408" stroke-width="3.5"/>
      <path d="M42,102 L34,136 L48,136 Z" fill="url(#ink-hatch)" opacity=".7"/>
      <path d="M36,48 L54,30 L86,30 L104,48 Z" fill="url(#skin-baki)" stroke="#050408" stroke-width="3.5" stroke-linejoin="round"/>
      <path d="M68,30 L86,30 L104,48 L68,48 Z" fill="url(#cross-hatch)" opacity=".55"/>
      <path d="M14,56 C10,42 30,38 42,48 L44,82 L22,94 L10,80 Z" fill="url(#skin-baki)" stroke="#050408" stroke-width="3.5" stroke-linejoin="round"/>
      <path d="M18,52 C26,56 32,64 28,74" fill="none" stroke="#050408" stroke-width="2.2"/>
      <path d="M22,64 L27,70 L24,78 M32,58 L35,68" fill="none" stroke="#8b2020" stroke-width="1.5"/>
      <path d="M16,54 C20,46 28,44 34,47" fill="none" stroke="#fff3e0" stroke-width="2.2" stroke-linecap="round"/>
      <path d="M98,48 C112,38 130,44 126,64 L124,90 L102,94 L94,74 Z" fill="url(#skin-baki-dk)" stroke="#050408" stroke-width="3.5" stroke-linejoin="round"/>
      <path d="M104,54 L120,66 M106,62 L120,74" stroke="#050408" stroke-width="1.8"/>
      <path d="M108,50 L124,62 L120,86 L102,88 Z" fill="url(#ink-hatch)" opacity=".55"/>
      <path d="M34,46 L106,46 L94,102 L46,102 Z" fill="url(#skin-baki)" stroke="#050408" stroke-width="3.5" stroke-linejoin="round"/>
      <path d="M70,46 L106,46 L94,102 L70,102 Z" fill="url(#cross-hatch)" opacity=".42"/>
      <path d="M38,66 Q54,74 69,66 Q84,74 100,66" fill="none" stroke="#050408" stroke-width="3"/>
      <line x1="70" y1="48" x2="70" y2="98" stroke="#050408" stroke-width="2.6"/>
      <path d="M54,76 L86,76 M55,85 L85,85 M57,94 L83,94" stroke="#050408" stroke-width="2.4"/>
      <path d="M40,56 L56,52 M42,61 L58,58 M82,52 L98,56" stroke="#050408" stroke-width="1.4"/>
      <line x1="42" y1="52" x2="84" y2="86" stroke="#ff1e42" stroke-width="3.5" stroke-linecap="round"/>
      <path d="M42,50 Q54,48 64,53" fill="none" stroke="#fff3e0" stroke-width="2.5" stroke-linecap="round"/>
      <path d="M56,34 L62,48 M84,34 L78,48 M70,38 L70,47" stroke="#050408" stroke-width="2.2"/>
      <path d="M44,32 L28,12 L48,18 L52,2 L66,14 L78,2 L84,18 L108,10 L94,30 L102,40 L88,42 L50,42 Z" fill="#2b080e" stroke="#050408" stroke-width="3.2" stroke-linejoin="round"/>
      <path d="M52,2 L66,14 L78,2 L84,18 L94,30" fill="none" stroke="#ff1e42" stroke-width="1.8" opacity=".7"/>
      <path d="M52,20 L88,20 L86,40 L70,48 L54,40 Z" fill="url(#skin-baki)" stroke="#050408" stroke-width="3.2"/>
      <path d="M54,24 L86,24 L82,31 L58,31 Z" fill="#050408"/>
      <polygon points="56,27 67,29 58,31" fill="#ff1e42"/>
      <polygon points="84,27 73,29 82,31" fill="#ff1e42"/>
      <circle cx="63" cy="29" r="1.3" fill="#fff"/>
      <circle cx="77" cy="29" r="1.3" fill="#fff"/>
      <path d="M60,38 L80,38 L77,44 L63,44 Z" fill="#ffffff" stroke="#050408" stroke-width="2"/>
      <path d="M65,38 L65,44 M70,38 L70,44 M75,38 L75,44 M61,41 L79,41" stroke="#050408" stroke-width="1.2"/>
      <path d="M80,21 L82,24 L85,22" fill="none" stroke="#8b0018" stroke-width="1.6"/>
    </svg>""",

    "Guerreiro": """
    <svg viewBox="0 0 140 150" class="char-svg">
      <path d="M44,46 L8,118 L36,112 L30,138 L72,114 Z" fill="#700014" stroke="#050408" stroke-width="3.5" stroke-linejoin="round"/>
      <path d="M44,46 L16,112 L46,106 Z" fill="url(#cross-hatch)" opacity=".6"/>
      <polygon points="94,86 130,6 136,14 104,92" fill="url(#steel-grad)" stroke="#050408" stroke-width="3.5" stroke-linejoin="round"/>
      <polygon points="98,86 130,10 120,42 96,82" fill="#ffffff" opacity=".8"/>
      <rect x="82" y="84" width="28" height="7" transform="rotate(-28 96 87)" fill="#f5c542" stroke="#050408" stroke-width="2.8"/>
      <path d="M42,96 L32,142 L56,142 L64,104 Z" fill="#3a435c" stroke="#050408" stroke-width="3.5"/>
      <path d="M74,104 L86,142 L110,142 L96,96 Z" fill="#23293b" stroke="#050408" stroke-width="3.5"/>
      <path d="M12,48 L48,34 L46,66 L16,66 Z" fill="url(#steel-grad)" stroke="#050408" stroke-width="3.5"/>
      <path d="M92,34 L128,48 L124,66 L94,66 Z" fill="#343d54" stroke="#050408" stroke-width="3.5"/>
      <path d="M18,66 L42,66 L40,94 L20,92 Z" fill="url(#skin-baki)" stroke="#050408" stroke-width="3.2"/>
      <path d="M24,72 L36,78 M24,80 L36,86" stroke="#050408" stroke-width="1.6"/>
      <path d="M34,44 L106,44 L96,100 L44,100 Z" fill="#4f5b78" stroke="#050408" stroke-width="3.5" stroke-linejoin="round"/>
      <path d="M70,44 L106,44 L96,100 L70,100 Z" fill="url(#cross-hatch)" opacity=".55"/>
      <path d="M46,56 L94,56 L70,84 Z" fill="#f5c542" stroke="#050408" stroke-width="2.8"/>
      <path d="M46,64 L64,74 M82,50 L92,62" stroke="#050408" stroke-width="2.2"/>
      <path d="M38,48 L66,48" stroke="#ffffff" stroke-width="2.5" opacity=".75"/>
      <path d="M52,32 L88,32 L92,48 L48,48 Z" fill="url(#skin-baki-dk)" stroke="#050408" stroke-width="3"/>
      <path d="M48,14 L92,14 L90,40 L70,49 L50,40 Z" fill="url(#skin-baki)" stroke="#050408" stroke-width="3.4"/>
      <path d="M44,18 L52,6 L70,12 L88,6 L96,18 L88,24 L52,24 Z" fill="#3a435c" stroke="#050408" stroke-width="3"/>
      <polygon points="54,27 66,29 56,32" fill="#ffe484" stroke="#050408" stroke-width="1.4"/>
      <polygon points="86,27 74,29 84,32" fill="#ffe484" stroke="#050408" stroke-width="1.4"/>
      <line x1="60" y1="22" x2="58" y2="42" stroke="#c90f2e" stroke-width="2.8"/>
      <path d="M62,40 L78,40" stroke="#050408" stroke-width="2.8"/>
      <path d="M72,22 L88,22 L88,40 L72,46 Z" fill="url(#ink-hatch)" opacity=".45"/>
    </svg>""",

    "Assassino": """
    <svg viewBox="0 0 140 150" class="char-svg">
      <path d="M54,42 C26,32 10,46 2,64 C20,60 32,54 52,58 Z" fill="#ff1e42" stroke="#050408" stroke-width="3.2"/>
      <path d="M50,48 C24,62 12,82 6,96 C26,86 38,72 54,62 Z" fill="#8b0018" stroke="#050408" stroke-width="3"/>
      <polygon points="94,78 136,52 124,78 96,88" fill="url(#steel-grad)" stroke="#050408" stroke-width="3"/>
      <polygon points="28,88 4,68 32,76 44,90" fill="url(#steel-grad)" stroke="#050408" stroke-width="3"/>
      <path d="M46,94 L28,142 L48,142 L64,104 Z" fill="#1b162b" stroke="#050408" stroke-width="3.5"/>
      <path d="M72,96 L94,142 L114,142 L88,96 Z" fill="#0f0c1a" stroke="#050408" stroke-width="3.5"/>
      <path d="M26,56 L46,46 L48,78 L30,90 Z" fill="url(#skin-baki)" stroke="#050408" stroke-width="3.2"/>
      <path d="M94,46 L116,58 L108,88 L90,78 Z" fill="url(#skin-baki-dk)" stroke="#050408" stroke-width="3.2"/>
      <path d="M30,62 L42,72 M98,60 L110,70" stroke="#050408" stroke-width="1.8"/>
      <rect x="28" y="76" width="16" height="10" fill="#dcd6e8" stroke="#050408" stroke-width="2.2"/>
      <rect x="94" y="76" width="16" height="10" fill="#dcd6e8" stroke="#050408" stroke-width="2.2"/>
      <path d="M44,44 L96,44 L90,98 L50,98 Z" fill="url(#skin-baki)" stroke="#050408" stroke-width="3.5"/>
      <path d="M44,44 L58,44 L56,96 L48,96 Z" fill="#211b36" stroke="#050408" stroke-width="3"/>
      <path d="M82,44 L96,44 L92,96 L84,96 Z" fill="#130f21" stroke="#050408" stroke-width="3"/>
      <path d="M56,62 L84,62 M70,48 L70,94 M58,72 L82,72 M59,82 L81,82" stroke="#050408" stroke-width="2.2"/>
      <path d="M70,44 L84,44 L82,96 L70,96 Z" fill="url(#ink-hatch)" opacity=".45"/>
      <path d="M46,24 L38,10 L56,16 L68,4 L80,16 L98,10 L92,26 L90,46 L50,46 Z" fill="#161224" stroke="#050408" stroke-width="3.2"/>
      <path d="M52,22 L88,22 L86,34 L54,34 Z" fill="url(#skin-baki)" stroke="#050408" stroke-width="2.5"/>
      <path d="M52,24 L88,24 L84,29 L56,29 Z" fill="#050408"/>
      <polygon points="56,26 66,28 58,31" fill="#ff1e42"/>
      <polygon points="84,26 74,28 82,31" fill="#ff1e42"/>
      <path d="M50,34 L90,34 L86,47 L54,47 Z" fill="#8b0018" stroke="#050408" stroke-width="2.8"/>
    </svg>""",

    "Mago": """
    <svg viewBox="0 0 140 150" class="char-svg">
      <circle cx="110" cy="34" r="20" fill="none" stroke="#00f0ff" stroke-width="2.4" stroke-dasharray="6 4"/>
      <polygon points="110,16 126,44 94,44" fill="none" stroke="#b84dff" stroke-width="2"/>
      <line x1="110" y1="36" x2="98" y2="142" stroke="#361459" stroke-width="7" stroke-linecap="round"/>
      <line x1="110" y1="36" x2="98" y2="142" stroke="#050408" stroke-width="2.4"/>
      <circle cx="110" cy="34" r="10" fill="#00f0ff" stroke="#050408" stroke-width="2.8"/>
      <circle cx="107" cy="30" r="3.5" fill="#ffffff"/>
      <path d="M36,46 L18,142 L98,142 L88,46 Z" fill="#230d45" stroke="#050408" stroke-width="3.5" stroke-linejoin="round"/>
      <path d="M64,46 L98,142 L62,142 Z" fill="url(#cross-hatch)" opacity=".6"/>
      <path d="M50,48 L78,48 L74,94 L54,94 Z" fill="url(#skin-baki)" stroke="#050408" stroke-width="3"/>
      <path d="M54,62 L74,62 M64,50 L64,92 M56,74 L72,74 M56,84 L72,84" stroke="#050408" stroke-width="2"/>
      <path d="M55,54 L62,60 M73,54 L66,60" stroke="#00f0ff" stroke-width="1.8"/>
      <path d="M44,50 L32,138 M84,50 L92,138" stroke="#00f0ff" stroke-width="2.5"/>
      <path d="M24,44 L64,4 L98,46 L64,54 Z" fill="#321163" stroke="#050408" stroke-width="3.5" stroke-linejoin="round"/>
      <path d="M64,4 L98,46 L64,54 Z" fill="url(#cross-hatch)" opacity=".65"/>
      <path d="M46,24 L82,24 L78,46 L50,46 Z" fill="#050408"/>
      <polygon points="51,32 62,35 53,38" fill="#00f0ff"/>
      <polygon points="77,32 66,35 75,38" fill="#00f0ff"/>
      <path d="M56,42 L72,42" stroke="#00f0ff" stroke-width="2" opacity=".7"/>
    </svg>""",
}

ENEMY_SVGS = {
    "monster": """
    <svg viewBox="0 0 140 150" class="char-svg">
      <path d="M44,28 C20,22 14,4 28,2 C36,12 46,16 54,20 Z" fill="#d9c6a3" stroke="#050408" stroke-width="3.4"/>
      <path d="M96,28 C120,22 126,4 112,2 C104,12 94,16 86,20 Z" fill="#a89472" stroke="#050408" stroke-width="3.4"/>
      <path d="M38,104 L26,144 L54,144 L62,108 Z" fill="#23361c" stroke="#050408" stroke-width="3.5"/>
      <path d="M78,108 L86,144 L114,144 L102,104 Z" fill="#14210f" stroke="#050408" stroke-width="3.5"/>
      <path d="M12,56 C12,38 36,36 48,46 L100,46 C112,36 130,42 128,64 L124,104 L98,108 L42,108 L16,102 Z" fill="url(#monster-skin)" stroke="#050408" stroke-width="3.5" stroke-linejoin="round"/>
      <path d="M70,46 L128,46 L122,106 L70,106 Z" fill="url(#cross-hatch)" opacity=".52"/>
      <path d="M40,68 Q56,78 70,68 Q84,78 100,68" fill="none" stroke="#050408" stroke-width="3.2"/>
      <line x1="70" y1="48" x2="70" y2="104" stroke="#050408" stroke-width="2.8"/>
      <path d="M52,80 L88,80 M54,92 L86,92" stroke="#050408" stroke-width="2.4"/>
      <path d="M22,64 L36,74 M24,78 L38,88 M104,64 L118,74" stroke="#050408" stroke-width="2.2"/>
      <line x1="46" y1="54" x2="92" y2="92" stroke="#ff1e42" stroke-width="3.2"/>
      <path d="M44,18 L96,18 L94,52 L46,52 Z" fill="url(#monster-skin)" stroke="#050408" stroke-width="3.5"/>
      <path d="M48,24 L92,24 L88,32 L52,32 Z" fill="#050408"/>
      <polygon points="52,27 65,30 54,33" fill="#ff2a2a"/>
      <polygon points="88,27 75,30 86,33" fill="#ff2a2a"/>
      <path d="M50,39 L90,39 L86,50 L54,50 Z" fill="#050408"/>
      <polygon points="54,39 58,49 63,39" fill="#ffffff"/>
      <polygon points="67,39 70,46 73,39" fill="#ffffff"/>
      <polygon points="77,39 82,49 86,39" fill="#ffffff"/>
    </svg>""",

    "skeleton": """
    <svg viewBox="0 0 140 150" class="char-svg">
      <polygon points="8,44 50,86 42,94 4,52" fill="url(#steel-grad)" stroke="#050408" stroke-width="3.4"/>
      <path d="M42,48 L98,48 L90,104 L50,104 Z" fill="#1e1a29" stroke="#050408" stroke-width="3.5"/>
      <path d="M48,56 L92,56 M50,68 L90,68 M54,80 L86,80" stroke="#efe9dc" stroke-width="5" stroke-linecap="round"/>
      <path d="M70,48 L98,48 L90,104 L70,104 Z" fill="url(#cross-hatch)" opacity=".6"/>
      <path d="M48,104 L38,144 L56,144 L64,108 Z" fill="#d8d0be" stroke="#050408" stroke-width="3.2"/>
      <path d="M76,108 L86,144 L104,144 L92,104 Z" fill="#b3aa96" stroke="#050408" stroke-width="3.2"/>
      <path d="M42,18 C42,4 98,4 98,18 L94,44 L82,54 L58,54 L46,44 Z" fill="#f2ece1" stroke="#050408" stroke-width="3.5"/>
      <path d="M70,6 C86,6 98,12 98,18 L94,44 L82,54 L70,54 Z" fill="url(#ink-hatch)" opacity=".55"/>
      <path d="M56,12 L62,22 L58,28" fill="none" stroke="#050408" stroke-width="2"/>
      <polygon points="50,24 66,29 53,36" fill="#050408"/>
      <polygon points="90,24 74,29 87,36" fill="#050408"/>
      <circle cx="58" cy="30" r="3.5" fill="#00ff88"/>
      <circle cx="82" cy="30" r="3.5" fill="#00ff88"/>
      <path d="M58,44 L82,44 M62,40 L62,52 M70,40 L70,52 M78,40 L78,52" stroke="#050408" stroke-width="2.2"/>
    </svg>""",

    "dragon": """
    <svg viewBox="0 0 140 150" class="char-svg">
      <path d="M62,58 L4,12 L18,80 L48,84 Z" fill="#7a0918" stroke="#050408" stroke-width="3.5" stroke-linejoin="round"/>
      <path d="M78,58 L136,12 L122,80 L92,84 Z" fill="#4a030d" stroke="#050408" stroke-width="3.5" stroke-linejoin="round"/>
      <path d="M78,58 L136,12 L122,80 L92,84 Z" fill="url(#cross-hatch)" opacity=".5"/>
      <path d="M44,50 L96,50 L104,132 L36,132 Z" fill="#c9182b" stroke="#050408" stroke-width="3.5"/>
      <path d="M54,60 L86,60 L88,126 L52,126 Z" fill="#f5a623" stroke="#050408" stroke-width="2.8"/>
      <path d="M54,74 L86,74 M54,90 L86,90 M54,106 L86,106" stroke="#050408" stroke-width="2.4"/>
      <path d="M48,26 L30,4 L58,18 Z" fill="#ffe484" stroke="#050408" stroke-width="3"/>
      <path d="M92,26 L110,4 L82,18 Z" fill="#c99012" stroke="#050408" stroke-width="3"/>
      <path d="M38,24 L102,24 L92,56 L48,56 Z" fill="#e62236" stroke="#050408" stroke-width="3.5"/>
      <polygon points="48,32 64,37 52,42" fill="#ffe484" stroke="#050408" stroke-width="1.5"/>
      <polygon points="92,32 76,37 88,42" fill="#ffe484" stroke="#050408" stroke-width="1.5"/>
      <path d="M52,46 L88,46 L80,58 L60,58 Z" fill="#ff9100" stroke="#050408" stroke-width="2.5"/>
    </svg>""",

    "ghost": """
    <svg viewBox="0 0 140 150" class="char-svg">
      <polygon points="46,18 54,4 64,14 70,2 76,14 86,4 94,18" fill="#f5c542" stroke="#050408" stroke-width="3"/>
      <path d="M38,32 C38,14 102,14 102,32 L118,136 L90,118 L70,144 L50,118 L22,136 Z" fill="#240c47" stroke="#050408" stroke-width="3.5" stroke-linejoin="round"/>
      <path d="M70,18 C90,18 102,24 102,32 L118,136 L90,118 L70,144 Z" fill="url(#cross-hatch)" opacity=".65"/>
      <path d="M50,64 L70,82 L90,64 M42,96 L70,112 L98,96" fill="none" stroke="#b84dff" stroke-width="3.5"/>
      <path d="M48,28 L92,28 L86,56 L54,56 Z" fill="#050408"/>
      <polygon points="53,36 66,40 56,44" fill="#ff1e42"/>
      <polygon points="87,36 74,40 84,44" fill="#ff1e42"/>
      <path d="M58,48 Q70,55 82,48" fill="none" stroke="#ffffff" stroke-width="2.4"/>
    </svg>""",
}

def _enemy_svg(enemy_name: str) -> str:
    n = enemy_name.lower()
    if any(k in n for k in ("esqueleto", "torto", "osso", "cavaleiro")):
        return ENEMY_SVGS["skeleton"]
    if any(k in n for k in ("dragão", "dragao", "dragon")):
        return ENEMY_SVGS["dragon"]
    if any(k in n for k in ("espectro", "sombra", "arcanista", "lich", "devorador", "rei", "bruxa", "vampiro")):
        return ENEMY_SVGS["ghost"]
    return ENEMY_SVGS["monster"]


# ============================================================
# INTERIOR DO CASTELO ASSOMBRADO POR ANDAR (FUNDO DA ARENA)
# ============================================================
def _build_castle_interior_svg(floor: int, t: dict) -> str:
    fl = max(1, min(5, floor))

    # Blocos de pedra gótica + arcos laterais + chão de lajotas em perspectiva
    base_arch = (
        f'<rect width="780" height="286" fill="url(#castle-wall)"/>'
        f'<rect width="780" height="236" fill="url(#stone-bricks)" opacity="0.85"/>'
        # Colunas laterais de pedra maciça
        f'<rect x="18" y="0" width="44" height="236" fill="{t["arch_fill"]}" stroke="#050408" stroke-width="2.5"/>'
        f'<rect x="718" y="0" width="44" height="236" fill="{t["arch_fill"]}" stroke="#050408" stroke-width="2.5"/>'
        f'<rect x="12" y="218" width="56" height="18" fill="#18131f" stroke="#050408" stroke-width="2"/>'
        f'<rect x="712" y="218" width="56" height="18" fill="#18131f" stroke="#050408" stroke-width="2"/>'
        # Arcos góticos secundários
        f'<path d="M98,236 L98,108 Q145,58 192,108 L192,236 Z" fill="{t["arch_fill"]}" stroke="#050408" stroke-width="2.5" opacity="0.92"/>'
        f'<path d="M588,236 L588,108 Q635,58 682,108 L682,236 Z" fill="{t["arch_fill"]}" stroke="#050408" stroke-width="2.5" opacity="0.92"/>'
    )

    # Tochas animadas nas colunas (cor muda por andar)
    torches = ""
    for tx in (68, 712):
        torches += (
            f'<g class="torch-grp">'
            f'<circle cx="{tx}" cy="116" r="46" fill="url(#torch-halo-g)" class="torch-flicker"/>'
            f'<rect x="{tx-4}" y="122" width="8" height="24" fill="#3a2820" stroke="#050408" stroke-width="1.8"/>'
            f'<path d="M{tx-8},124 L{tx+8},124 L{tx+5},132 L{tx-5},132 Z" fill="#52465c" stroke="#050408" stroke-width="1.5"/>'
            f'<path d="M{tx},92 Q{tx+11},108 {tx},124 Q{tx-11},108 {tx},92 Z" fill="{t["torch_core"]}" class="torch-flicker"/>'
            f'<path d="M{tx},102 Q{tx+5},112 {tx},122 Q{tx-5},112 {tx},102 Z" fill="#ffffff" opacity="0.85" class="torch-flicker"/>'
            f'</g>'
        )

    # Elementos exclusivos de cada andar (terror progressivo)
    centerpiece = ""
    if fl == 1:
        # ANDAR 1: Masmorra úmida com janela gradeada, lua pálida e correntes penduradas
        centerpiece = (
            f'<path d="M312,236 L312,92 Q390,26 468,92 L468,236 Z" fill="{t["window_glow"]}" stroke="#050408" stroke-width="3.5"/>'
            f'<circle cx="390" cy="96" r="30" fill="{t["moon_core"]}" opacity="0.72"/>'
            f'<g stroke="#08070d" stroke-width="4">'
            f'<line x1="340" y1="62" x2="340" y2="236"/><line x1="373" y1="48" x2="373" y2="236"/>'
            f'<line x1="407" y1="48" x2="407" y2="236"/><line x1="440" y1="62" x2="440" y2="236"/>'
            f'<line x1="312" y1="120" x2="468" y2="120"/><line x1="312" y1="175" x2="468" y2="175"/>'
            f'</g>'
            # Correntes balançando
            f'<g class="chain-sway" stroke="#2c3242" stroke-width="3" fill="none">'
            f'<path d="M238,0 L238,95"/><circle cx="238" cy="104" r="9"/>'
            f'<path d="M542,0 L542,78"/><circle cx="542" cy="87" r="9"/>'
            f'</g>'
        )

    elif fl == 2:
        # ANDAR 2: Cripta dos Ossos com nichos de crânios, teias e luz espectral violeta
        skulls = ""
        for sx, sy in ((130, 152), (160, 152), (145, 182), (620, 152), (650, 152), (635, 182)):
            skulls += (
                f'<g opacity="0.72"><circle cx="{sx}" cy="{sy}" r="8" fill="#c9bfcf" stroke="#050408" stroke-width="1.6"/>'
                f'<circle cx="{sx-3}" cy="{sy}" r="1.8" fill="#180828"/>'
                f'<circle cx="{sx+3}" cy="{sy}" r="1.8" fill="#180828"/></g>'
            )
        centerpiece = (
            f'<path d="M298,236 L298,86 Q390,18 482,86 L482,236 Z" fill="{t["window_glow"]}" stroke="#050408" stroke-width="3.5"/>'
            f'<circle cx="390" cy="96" r="36" fill="none" stroke="#c77dff" stroke-width="2" stroke-dasharray="6 4" opacity="0.65"/>'
            f'<path d="M390,46 L390,236 M325,112 L455,112 M302,168 L478,168" stroke="#0a0612" stroke-width="3.5"/>'
            # Teias de aranha nos cantos do arco
            f'<path d="M98,108 Q128,125 148,88 M98,132 Q132,140 162,96 M682,108 Q652,125 632,88" stroke="#8a74a8" stroke-width="1.2" fill="none" opacity="0.45"/>'
            f'{skulls}'
            f'<g class="chain-sway" stroke="#473363" stroke-width="3" fill="none">'
            f'<path d="M245,0 L245,112"/><path d="M535,0 L535,102"/>'
            f'</g>'
        )

    elif fl == 3:
        # ANDAR 3: Catedral Profanada com rosácea rubra, vitrais estilhaçados e estandartes rasgados
        centerpiece = (
            f'<path d="M290,236 L290,82 Q390,12 490,82 L490,236 Z" fill="{t["window_glow"]}" stroke="#050408" stroke-width="4"/>'
            f'<circle cx="390" cy="98" r="44" fill="#990d2a" stroke="#050408" stroke-width="3.5" class="glow-pulse"/>'
            f'<circle cx="390" cy="98" r="24" fill="#ff1e42" stroke="#050408" stroke-width="2.5" opacity="0.75"/>'
            f'<g stroke="#080408" stroke-width="3">'
            f'<line x1="390" y1="42" x2="390" y2="236"/><line x1="336" y1="98" x2="444" y2="98"/>'
            f'<line x1="352" y1="60" x2="428" y2="136"/><line x1="428" y1="60" x2="352" y2="136"/>'
            f'</g>'
            # Estandartes rasgados de guerra
            f'<polygon points="122,74 168,74 164,195 145,168 126,198" fill="#6b0018" stroke="#050408" stroke-width="2.5"/>'
            f'<polygon points="612,74 658,74 654,198 635,170 616,195" fill="#6b0018" stroke="#050408" stroke-width="2.5"/>'
            # Relâmpago cruzando o vitral
            f'<polyline points="370,48 394,88 378,104 412,162" fill="none" stroke="#ff99aa" stroke-width="2.5" class="window-flash"/>'
        )

    elif fl == 4:
        # ANDAR 4: Torre da Fornalha — paredes rachadas com lava incandescente, grades e brasas
        embers = "".join(
            f'<circle cx="{ex}" cy="{ey}" r="2.2" fill="#ffb300" class="ember-rise" style="animation-delay:{d}s"/>'
            for ex, ey, d in ((165, 220, 0.0), (260, 210, 0.8), (360, 225, 1.5), (455, 215, 0.4), (565, 222, 1.1), (640, 212, 1.9))
        )
        centerpiece = (
            f'<path d="M286,236 L286,78 Q390,10 494,78 L494,236 Z" fill="{t["window_glow"]}" stroke="#050408" stroke-width="4"/>'
            f'<circle cx="390" cy="104" r="46" fill="#ff5500" opacity="0.55" class="glow-pulse"/>'
            # Rachaduras incandescentes nas paredes
            f'<g stroke="#ff6d00" stroke-width="2.8" fill="none" class="glow-pulse">'
            f'<polyline points="118,18 142,68 128,118 156,174 140,236"/>'
            f'<polyline points="662,22 638,76 654,126 626,184 644,236"/>'
            f'<polyline points="292,155 344,132 390,158 438,128 490,152"/>'
            f'</g>'
            # Correntes pesadas com espetos
            f'<g class="chain-sway" stroke="#261410" stroke-width="4" fill="none">'
            f'<path d="M232,0 L232,148"/><path d="M548,0 L548,148"/>'
            f'</g>'
            f'{embers}'
        )

    else:
        # ANDAR 5: Pináculo do Eclipse — catedral destruída, Eclipse Total e Trono do Rei Eterno
        embers = "".join(
            f'<circle cx="{ex}" cy="{ey}" r="2.5" fill="#ff1e42" class="ember-rise" style="animation-delay:{d}s"/>'
            for ex, ey, d in ((140, 225, 0.2), (245, 218, 0.9), (335, 226, 1.4), (445, 220, 0.5), (540, 224, 1.2), (650, 216, 1.8))
        )
        centerpiece = (
            # Céu aberto atrás dos pilares quebrados revelando o Eclipse
            f'<path d="M245,236 L245,42 Q390,-10 535,42 L535,236 Z" fill="#18000c" stroke="#050408" stroke-width="4"/>'
            f'<circle cx="390" cy="88" r="56" fill="#ff0a37" opacity="0.78" class="glow-pulse"/>'
            f'<circle cx="390" cy="88" r="46" fill="#050106" stroke="#ff5c7a" stroke-width="3"/>'
            # Círculo rúnico amaldiçoado atrás do trono
            f'<circle cx="390" cy="148" r="64" fill="none" stroke="#ff1e42" stroke-width="1.8" stroke-dasharray="8 6" opacity="0.5"/>'
            # Silhueta do Trono de Obsidiana no fundo
            f'<polygon points="346,236 352,138 368,158 378,118 390,148 402,118 412,158 428,138 434,236" '
            f'fill="#09030c" stroke="#ff1e42" stroke-width="2"/>'
            f'<polyline points="315,24 342,84 326,102 356,162" fill="none" stroke="#ff4769" stroke-width="2.6" class="window-flash"/>'
            f'<polyline points="468,18 440,78 456,96 424,158" fill="none" stroke="#ff4769" stroke-width="2.6" class="window-flash" style="animation-delay:1.4s"/>'
            f'{embers}'
        )

    # Piso de pedra do salão em perspectiva
    floor_tiles = (
        f'<rect x="0" y="236" width="780" height="50" fill="url(#castle-floor)"/>'
        f'<g stroke="{t["floor_accent"]}" stroke-width="1.2" opacity="0.22">'
        f'<line x1="390" y1="236" x2="390" y2="286"/>'
        f'<line x1="295" y1="236" x2="210" y2="286"/><line x1="485" y1="236" x2="570" y2="286"/>'
        f'<line x1="200" y1="236" x2="40" y2="286"/><line x1="580" y1="236" x2="740" y2="286"/>'
        f'<line x1="0" y1="258" x2="780" y2="258"/>'
        f'</g>'
    )

    return (
        f'<svg viewBox="0 0 780 286" preserveAspectRatio="xMidYMid slice" class="interior-bg">'
        f'<defs>'
        f'<linearGradient id="castle-wall" x1="0%" y1="0%" x2="0%" y2="100%">'
        f'<stop offset="0%" stop-color="{t["wall_top"]}"/>'
        f'<stop offset="100%" stop-color="{t["wall_bot"]}"/>'
        f'</linearGradient>'
        f'<linearGradient id="castle-floor" x1="0%" y1="0%" x2="0%" y2="100%">'
        f'<stop offset="0%" stop-color="#191020"/>'
        f'<stop offset="100%" stop-color="#050308"/>'
        f'</linearGradient>'
        f'<radialGradient id="torch-halo-g" cx="50%" cy="50%" r="50%">'
        f'<stop offset="0%" stop-color="{t["torch_halo"]}"/>'
        f'<stop offset="100%" stop-color="rgba(0,0,0,0)"/>'
        f'</radialGradient>'
        f'<pattern id="stone-bricks" width="52" height="24" patternUnits="userSpaceOnUse">'
        f'<path d="M0,0 L52,0 M0,12 L52,12 M26,0 L26,12 M0,12 L0,24 M52,12 L52,24" '
        f'stroke="{t["brick_line"]}" stroke-width="1.2" fill="none"/>'
        f'</pattern>'
        f'</defs>'
        f'{base_arch}{centerpiece}{torches}{floor_tiles}'
        f'</svg>'
    )


# ============================================================
# ARENA ANIME + INTERIOR DO CASTELO + ENGINE DE SFX DE LUTA
# ============================================================
ARENA_TEMPLATE = r"""<!DOCTYPE html>
<html><head><meta charset="UTF-8">
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel+Decorative:wght@900&family=Noto+Sans+JP:wght@900&family=Rajdhani:wght@700&display=swap');
* { box-sizing: border-box; margin: 0; padding: 0; }
body { background: transparent; overflow: hidden; font-family: 'Rajdhani', sans-serif; }

.arena {
  position: relative; height: 286px; overflow: hidden;
  background: #07040b;
  border: 2.5px solid #050408; outline: 2px solid __FLOOR_ACCENT__;
  box-shadow: inset 0 0 65px rgba(0,0,0,.92);
}

.interior-bg {
  position: absolute; inset: 0; width: 100%; height: 100%;
  pointer-events: none; z-index: 1;
}

.screentone {
  position: absolute; inset: 0; pointer-events: none; z-index: 2;
  background-image: radial-gradient(rgba(255,255,255,.055) 1px, transparent 1px);
  background-size: 6px 6px;
}

.floor-line {
  position: absolute; bottom: 50px; left: 0; right: 0; height: 3px; z-index: 3;
  background: linear-gradient(90deg, transparent, __FLOOR_ACCENT__, #f5c542, __FLOOR_ACCENT__, transparent);
}

/* Animações do cenário interno do castelo */
@keyframes torch-flicker {
  0%, 100% { opacity: 0.92; transform: scale(1); }
  40%      { opacity: 0.72; transform: scale(0.95); }
  70%      { opacity: 1.00; transform: scale(1.06); }
}
@keyframes chain-sway {
  0%, 100% { transform: rotate(-1.5deg); }
  50%      { transform: rotate(1.5deg); }
}
@keyframes glow-pulse {
  0%, 100% { opacity: 0.65; }
  50%      { opacity: 1; }
}
@keyframes window-flash {
  0%, 82%, 100% { opacity: 0; }
  85%           { opacity: 0.95; }
  88%           { opacity: 0.15; }
  91%           { opacity: 1; }
}
@keyframes ember-rise {
  0%   { transform: translateY(0) scale(1); opacity: 0.9; }
  100% { transform: translateY(-130px) scale(0.3); opacity: 0; }
}
.torch-flicker { transform-box: fill-box; transform-origin: bottom center; animation: torch-flicker 1.3s ease-in-out infinite; }
.chain-sway    { transform-origin: top center; animation: chain-sway 4.5s ease-in-out infinite; }
.glow-pulse    { animation: glow-pulse 2.4s ease-in-out infinite; }
.window-flash  { animation: window-flash 5.2s ease-in-out infinite; }
.ember-rise    { animation: ember-rise 3.4s linear infinite; }

.danger-vignette {
  position: absolute; inset: 0; pointer-events: none; z-index: 14;
  box-shadow: inset 0 0 58px rgba(255, 20, 50, .75);
  animation: danger-pulse 1.05s ease-in-out infinite;
}
@keyframes danger-pulse { 0%,100% { opacity: .45; } 50% { opacity: .98; } }

.speedlines {
  position: absolute; inset: -40px; pointer-events: none; z-index: 11; opacity: 0;
  background: repeating-conic-gradient(from 0deg, rgba(255,255,255,.26) 0deg 2deg, transparent 2deg 10deg);
  -webkit-mask-image: radial-gradient(circle, transparent 30%, black 70%);
  mask-image: radial-gradient(circle, transparent 30%, black 70%);
}
.has-impact .speedlines, .vfx-ult .speedlines { animation: speed-burst .55s ease-out forwards; }
@keyframes speed-burst {
  0% { opacity: 0; transform: scale(1.25) rotate(0deg); }
  20% { opacity: .9; transform: scale(1) rotate(5deg); }
  100% { opacity: 0; transform: scale(1.1) rotate(12deg); }
}

.has-impact { animation: impact-shake .48s cubic-bezier(.36,.07,.19,.97) both; }
@keyframes impact-shake {
  0%   { transform: translate(0,0); filter: invert(1) contrast(340%) grayscale(1); }
  15%  { transform: translate(-8px, 4px); filter: invert(1) contrast(340%) grayscale(1); }
  24%  { transform: translate(9px, -5px); filter: none; }
  45%  { transform: translate(-5px, 3px); }
  70%  { transform: translate(3px, -2px); }
  100% { transform: translate(0,0); }
}

.top-hud {
  position: relative; z-index: 8; padding: 10px 14px 0;
  display: flex; justify-content: space-between; align-items: flex-start; gap: 14px;
}
.hud-side { flex: 1; max-width: 44%; }
.hud-meta { display: flex; justify-content: space-between; font-size: 11px; font-weight: 700; letter-spacing: .06em; margin-bottom: 3px; }
.hud-name-h { color: #ffe484; text-shadow: 1px 1px 0 #000; }
.hud-name-e { color: #ff6b81; text-shadow: 1px 1px 0 #000; }
.hud-nums   { color: #fff; text-shadow: 1px 1px 0 #000; }
.hp-track {
  position: relative; height: 12px; background: #07050a;
  border: 2px solid #050408; outline: 1px solid rgba(255,255,255,.22);
  transform: skewX(-16deg); overflow: hidden;
}
.hp-delay { position: absolute; inset: 0 auto 0 0; background: #fff4b8; transition: width 1.05s cubic-bezier(.22, 1, .36, 1) .18s; }
.hp-real  { position: absolute; inset: 0 auto 0 0; transition: width .22s ease-out; }
.hero-real  { background: linear-gradient(90deg, #b80022, #ff1e42 70%, #ff758c); }
.enemy-real { background: linear-gradient(90deg, #7000b8, #ff1e42 75%, #ff8a65); }

.vs-mark {
  font-family: 'Cinzel Decorative', serif; font-weight: 900; font-size: 13px;
  color: rgba(255, 228, 132, .65); padding-top: 8px; text-shadow: 2px 2px 0 #000;
}

.char-wrap {
  position: absolute; bottom: 46px; width: 136px; height: 148px; z-index: 6;
  display: flex; flex-direction: column; align-items: center; justify-content: flex-end;
}
.hero-wrap  { left: 9%; }
.enemy-wrap { right: 9%; }
.char-svg { width: 128px; height: 138px; overflow: visible; filter: drop-shadow(0 6px 8px rgba(0,0,0,.95)); }
.enemy-wrap .char-svg { transform: scaleX(-1); }

.hero-wrap  .char-inner { animation: idle-breathe 2s ease-in-out infinite; transform-origin: bottom center; }
.enemy-wrap .char-inner { animation: idle-breathe 2.3s ease-in-out infinite .4s; transform-origin: bottom center; }
@keyframes idle-breathe { 0%,100% { transform: scaleY(1) translateY(0); } 50% { transform: scaleY(1.035) translateY(-2px); } }

.aura-ring {
  position: absolute; bottom: 6px; left: 50%; transform: translateX(-50%);
  width: 132px; height: 132px; border-radius: 50%; pointer-events: none; z-index: -1;
  filter: url(#anime-aura); opacity: .85;
  animation: aura-flicker .8s ease-in-out infinite alternate;
}
.aura-hero { background: radial-gradient(circle, __HERO_AURA__ 0%, transparent 68%); }
.aura-boss { background: radial-gradient(circle, #ff1e42 0%, #8b00ff 42%, transparent 70%); }
@keyframes aura-flicker { 0% { transform: translateX(-50%) scale(.95); } 100% { transform: translateX(-50%) scale(1.14) translateY(-8px); } }

.menacing {
  position: absolute; top: 8px; left: -12px; pointer-events: none; z-index: 9;
  font-family: 'Noto Sans JP', sans-serif; font-weight: 900; font-size: 16px;
  color: #b84dff; -webkit-text-stroke: 1px #050408; text-shadow: 2px 2px 0 #050408;
  animation: gogo 1.4s ease-in-out infinite;
}
@keyframes gogo { 0%,100% { transform: translate(0,0) rotate(-10deg); opacity: .75; } 50% { transform: translate(-4px,-7px) rotate(-6deg); opacity: 1; } }

.char-tag {
  margin-top: 1px; font-size: 10px; font-weight: 700; letter-spacing: .12em;
  text-transform: uppercase; padding: 1px 10px; background: #050408;
  border: 1px solid currentColor; transform: skewX(-12deg);
}

.anim-hero-attack .hero-wrap  { animation: hero-dash .46s cubic-bezier(.2,.9,.3,1) forwards; }
@keyframes hero-dash { 0% { transform: translateX(0); } 35% { transform: translateX(120px) scale(1.1) skewX(-9deg); } 65% { transform: translateX(96px) scale(1.04); } 100% { transform: translateX(0); } }
.anim-hero-magic .hero-wrap   { animation: hero-cast .55s ease forwards; }
@keyframes hero-cast { 0%,100% { transform: translateY(0); filter: none; } 45% { transform: translateY(-14px) scale(1.08); filter: drop-shadow(0 0 20px #00f0ff); } }
.anim-hero-fury .hero-wrap    { animation: hero-fury .5s ease forwards; }
@keyframes hero-fury { 0% { transform: translateX(0) scale(1); } 35% { transform: translateX(132px) scale(1.18); filter: drop-shadow(0 0 22px #ff1e42); } 100% { transform: translateX(0) scale(1); } }
.anim-hero-block .hero-wrap   { animation: hero-block .45s ease forwards; }
@keyframes hero-block { 0%,100% { transform: translateX(0); } 35% { transform: translateX(16px) scale(1.06); filter: drop-shadow(0 0 18px #f5c542); } }
.anim-hero-dodge .hero-wrap   { animation: hero-dodge .46s ease forwards; }
@keyframes hero-dodge { 0%,100% { transform: translate(0,0); opacity: 1; } 35% { transform: translate(-38px,-16px) skewX(16deg); opacity: .5; } }
.anim-hero-hit .hero-wrap     { animation: char-hurt .42s ease forwards; }
@keyframes char-hurt { 0%,100% { transform: translateX(0); } 20% { transform: translateX(-16px); filter: brightness(2.8) saturate(2); } 55% { transform: translateX(8px); } }
.anim-hero-death .hero-wrap   { animation: hero-die .95s ease forwards; }
@keyframes hero-die { 0% { opacity: 1; } 100% { transform: translateY(24px) rotate(-85deg) scale(.5); opacity: 0; } }
.anim-enemy-stun .enemy-wrap  { animation: en-stun .55s ease forwards; }
@keyframes en-stun { 0%,100% { transform: rotate(0); } 30% { transform: rotate(10deg); } 65% { transform: rotate(-10deg); } }
.anim-enemy-death .enemy-wrap { animation: en-die .8s ease forwards; }
@keyframes en-die { 0% { opacity: 1; } 25% { filter: brightness(4); transform: scale(1.15); } 100% { opacity: 0; transform: scale(.2) translateY(30px); } }

.vfx-layer { position: absolute; right: 8%; bottom: 60px; width: 155px; height: 155px; pointer-events: none; z-index: 15; }
.vfx-slash-arc { stroke-dasharray: 260; stroke-dashoffset: 260; animation: slash-draw .4s ease-out forwards; }
@keyframes slash-draw { 0% { stroke-dashoffset: 260; opacity: 1; } 60% { stroke-dashoffset: 0; opacity: 1; } 100% { stroke-dashoffset: -120; opacity: 0; } }
.vfx-magic-ring { transform-origin: 75px 75px; animation: magic-pop .55s ease-out forwards; }
@keyframes magic-pop { 0% { transform: scale(.2) rotate(0deg); opacity: 1; } 65% { transform: scale(1.18) rotate(90deg); opacity: .95; } 100% { transform: scale(1.5) rotate(140deg); opacity: 0; } }

.jp-sfx {
  position: absolute; top: 88px; right: 27%; z-index: 19; pointer-events: none;
  font-family: 'Noto Sans JP', sans-serif; font-weight: 900; font-size: 24px;
  color: #ffffff; -webkit-text-stroke: 1.6px #050408;
  text-shadow: 4px 4px 0 #ff1e42, 0 0 14px rgba(255,30,66,.85);
  transform: rotate(-12deg) skewX(-10deg);
  animation: jp-pop .85s cubic-bezier(.16,1,.3,1) forwards;
}
@keyframes jp-pop {
  0% { opacity: 0; transform: scale(2.1) rotate(-18deg); }
  22% { opacity: 1; transform: scale(1) rotate(-12deg); }
  80% { opacity: 1; transform: scale(1.06) rotate(-10deg); }
  100% { opacity: 0; transform: translateY(-20px) scale(.85) rotate(-8deg); }
}

.dmg-num {
  position: absolute; font-family: 'Cinzel Decorative', serif; font-weight: 900;
  font-size: 27px; pointer-events: none; z-index: 18;
  -webkit-text-stroke: 1.5px #050408; text-shadow: 3px 3px 0 #050408, 0 0 14px currentColor;
  animation: dmg-pop .95s cubic-bezier(.18,.89,.32,1.28) forwards;
}
@keyframes dmg-pop {
  0%   { opacity: 1; transform: translateY(10px) scale(1.6) rotate(-6deg); }
  35%  { opacity: 1; transform: translateY(-22px) scale(1.05) rotate(2deg); }
  100% { opacity: 0; transform: translateY(-56px) scale(.8); }
}
.callout-pop {
  position: absolute; top: 52px; left: 50%; transform: translateX(-50%) skewX(-12deg);
  font-family: 'Cinzel Decorative', serif; font-weight: 900; font-size: 21px;
  color: #ffe484; -webkit-text-stroke: 1.2px #050408;
  text-shadow: 3px 3px 0 #ff1e42, 0 0 18px rgba(255, 228, 132, .9);
  pointer-events: none; z-index: 20; animation: callout-anim 1.05s ease forwards;
}
@keyframes callout-anim {
  0% { opacity: 0; transform: translateX(-50%) scale(1.8) skewX(-12deg); }
  20% { opacity: 1; transform: translateX(-50%) scale(1) skewX(-12deg); }
  80% { opacity: 1; transform: translateX(-50%) scale(1.04) skewX(-12deg); }
  100% { opacity: 0; transform: translateX(-50%) translateY(-16px) skewX(-12deg); }
}

.cutin-bar {
  position: absolute; left: -12%; right: -12%; top: 36%; z-index: 25;
  transform: rotate(-4deg); padding: 10px 0; text-align: center; pointer-events: none;
  background: linear-gradient(90deg, #050408 0%, __CUTIN_COLOR__ 50%, #050408 100%);
  border-top: 3px solid #fff; border-bottom: 3px solid #fff;
  box-shadow: 0 0 30px __CUTIN_COLOR__;
  animation: cutin-slide 1.55s cubic-bezier(.16, 1, .3, 1) forwards;
}
.cutin-jp { font-family: 'Noto Sans JP', sans-serif; font-size: 11px; letter-spacing: .35em; color: #fff; text-shadow: 1px 1px 0 #000; }
.cutin-title { font-family: 'Cinzel Decorative', serif; font-weight: 900; font-size: 18px; letter-spacing: .14em; color: #fff; text-shadow: 2px 2px 0 #000; }
@keyframes cutin-slide {
  0%   { opacity: 0; transform: rotate(-4deg) translateX(-110%) scaleY(.3); }
  16%  { opacity: 1; transform: rotate(-4deg) translateX(0) scaleY(1); }
  78%  { opacity: 1; transform: rotate(-4deg) translateX(0) scaleY(1); }
  100% { opacity: 0; transform: rotate(-4deg) translateX(110%) scaleY(.3); }
}
</style>
</head>
<body>
<svg style="position:absolute;width:0;height:0;overflow:hidden">
  <defs>
    <pattern id="ink-hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">
      <line x1="0" y1="0" x2="0" y2="6" stroke="#050408" stroke-width="1.6"/>
    </pattern>
    <pattern id="cross-hatch" width="6" height="6" patternUnits="userSpaceOnUse">
      <path d="M0,0 L6,6 M6,0 L0,6" stroke="#050408" stroke-width="1.35"/>
    </pattern>
    <linearGradient id="skin-baki" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f2c49b"/>
      <stop offset="52%" stop-color="#d48c60"/>
      <stop offset="100%" stop-color="#8a472b"/>
    </linearGradient>
    <linearGradient id="skin-baki-dk" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#cf865b"/>
      <stop offset="100%" stop-color="#6b321d"/>
    </linearGradient>
    <linearGradient id="monster-skin" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#5d824b"/>
      <stop offset="55%" stop-color="#3a572d"/>
      <stop offset="100%" stop-color="#192912"/>
    </linearGradient>
    <linearGradient id="steel-grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="45%" stop-color="#b4c2d4"/>
      <stop offset="100%" stop-color="#4e5a6e"/>
    </linearGradient>
    <filter id="anime-aura">
      <feTurbulence type="fractalNoise" baseFrequency="0.04 0.14" numOctaves="2" result="noise">
        <animate attributeName="baseFrequency" dur="1.1s" values="0.04 0.14;0.07 0.22;0.04 0.14" repeatCount="indefinite"/>
      </feTurbulence>
      <feDisplacementMap in="SourceGraphic" in2="noise" scale="16"/>
    </filter>
  </defs>
</svg>

<div class="arena __ARENA_CLASSES__">
  __INTERIOR_SVG__
  <div class="screentone"></div>
  <div class="speedlines"></div>
  __DANGER_HTML__

  <div class="top-hud">
    <div class="hud-side">
      <div class="hud-meta">
        <span class="hud-name-h">__HERO_NAME__</span>
        <span class="hud-nums">__HERO_HP_TEXT__</span>
      </div>
      <div class="hp-track">
        <div class="hp-delay" id="hDelay" style="width:__HERO_PREV_PCT__%"></div>
        <div class="hp-real hero-real" style="width:__HERO_CUR_PCT__%"></div>
      </div>
    </div>
    <div class="vs-mark">VS</div>
    __ENEMY_HUD_HTML__
  </div>

  <div class="char-wrap hero-wrap">
    __HERO_AURA_HTML__
    <div class="char-inner">__HERO_SVG__</div>
    <div class="char-tag" style="color:__HERO_COLOR__">__HERO_NAME__</div>
  </div>

  __ENEMY_SPRITE_HTML__
  __VFX_HTML__
  __JP_SFX_HTML__
  __DMG_HTML__
  __CALLOUT_HTML__
  __CUTIN_HTML__

  <div class="floor-line"></div>
</div>

<script>
setTimeout(() => {
  const hd = document.getElementById('hDelay');
  if (hd) hd.style.width = '__HERO_CUR_PCT__%';
  const ed = document.getElementById('eDelay');
  if (ed) ed.style.width = '__ENEMY_CUR_PCT__%';
}, 70);

let _ctx = null, _noiseBuf = null, _distCurve = null;
function getAudio() {
  if (!_ctx) _ctx = new (window.AudioContext || window.webkitAudioContext)();
  if (_ctx.state === 'suspended') _ctx.resume();
  if (!_noiseBuf) {
    const sr = _ctx.sampleRate;
    _noiseBuf = _ctx.createBuffer(1, sr * 1.2, sr);
    const data = _noiseBuf.getChannelData(0);
    for (let i = 0; i < data.length; i++) data[i] = Math.random() * 2 - 1;
  }
  if (!_distCurve) {
    _distCurve = new Float32Array(256);
    for (let i = 0; i < 256; i++) {
      const x = (i * 2) / 256 - 1;
      _distCurve[i] = ((3 + 22) * x * 20 * (Math.PI / 180)) / (Math.PI + 22 * Math.abs(x));
    }
  }
  return _ctx;
}

function noiseBurst(ctx, t, dur, fType, fStart, fEnd, q, vol, distort=false) {
  const src = ctx.createBufferSource(); src.buffer = _noiseBuf;
  const flt = ctx.createBiquadFilter(); flt.type = fType; flt.Q.setValueAtTime(q, t);
  flt.frequency.setValueAtTime(fStart, t);
  flt.frequency.exponentialRampToValueAtTime(Math.max(20, fEnd), t + dur);
  const g = ctx.createGain();
  g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.001, t + dur);
  src.connect(flt);
  if (distort) { const ws = ctx.createWaveShaper(); ws.curve = _distCurve; flt.connect(ws); ws.connect(g); }
  else { flt.connect(g); }
  g.connect(ctx.destination); src.start(t); src.stop(t + dur + 0.02);
}

function toneDrop(ctx, t, dur, type, fStart, fEnd, vol, distort=false) {
  const osc = ctx.createOscillator(); osc.type = type;
  osc.frequency.setValueAtTime(fStart, t);
  osc.frequency.exponentialRampToValueAtTime(Math.max(18, fEnd), t + dur);
  const g = ctx.createGain();
  g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.001, t + dur);
  if (distort) { const ws = ctx.createWaveShaper(); ws.curve = _distCurve; osc.connect(ws); ws.connect(g); }
  else { osc.connect(g); }
  g.connect(ctx.destination); osc.start(t); osc.stop(t + dur + 0.02);
}

function playAnimeSfx(kind, delayMs = 0) {
  if (localStorage.getItem('dc_sfx') !== '1' || !kind) return;
  setTimeout(() => {
    try {
      const ctx = getAudio();
      const t = ctx.currentTime + 0.01;
      if (kind === 'slash') {
        noiseBurst(ctx, t, 0.16, 'bandpass', 3400, 380, 2.2, 0.24);
        toneDrop(ctx, t, 0.09, 'sawtooth', 1950, 720, 0.05);
        toneDrop(ctx, t + 0.04, 0.14, 'sine', 160, 42, 0.26, true);
      } else if (kind === 'crit') {
        noiseBurst(ctx, t, 0.075, 'bandpass', 1850, 520, 1.4, 0.36, true);
        noiseBurst(ctx, t + 0.02, 0.28, 'lowpass', 900, 110, 1.0, 0.24);
        toneDrop(ctx, t, 0.36, 'sine', 145, 25, 0.42, true);
        toneDrop(ctx, t, 0.11, 'triangle', 680, 110, 0.16);
      } else if (kind === 'parry') {
        [1520, 2410, 3890, 5340].forEach((freq, i) => {
          toneDrop(ctx, t, 0.46 - i * 0.04, i % 2 ? 'triangle' : 'sine', freq, freq * 0.96, 0.09 / (i + 1));
        });
        noiseBurst(ctx, t, 0.045, 'highpass', 4200, 7000, 1.0, 0.25);
        toneDrop(ctx, t, 0.14, 'sine', 210, 55, 0.25, true);
      } else if (kind === 'magic') {
        toneDrop(ctx, t, 0.28, 'sawtooth', 540, 120, 0.11);
        toneDrop(ctx, t, 0.28, 'sawtooth', 553, 116, 0.10);
        toneDrop(ctx, t, 0.16, 'sine', 1100, 2600, 0.07);
        noiseBurst(ctx, t + 0.06, 0.26, 'bandpass', 1600, 240, 4.0, 0.22);
        toneDrop(ctx, t + 0.07, 0.25, 'sine', 130, 36, 0.26, true);
      } else if (kind === 'ult') {
        noiseBurst(ctx, t, 0.13, 'highpass', 400, 4200, 1.6, 0.22);
        toneDrop(ctx, t + 0.10, 0.68, 'sine', 115, 22, 0.48, true);
        toneDrop(ctx, t + 0.10, 0.55, 'sawtooth', 165, 32, 0.14, true);
        noiseBurst(ctx, t + 0.11, 0.42, 'lowpass', 1400, 120, 1.2, 0.28, true);
        toneDrop(ctx, t + 0.11, 0.40, 'triangle', 1920, 1780, 0.07);
      } else if (kind === 'dodge') {
        noiseBurst(ctx, t, 0.18, 'bandpass', 500, 3600, 2.8, 0.22);
        toneDrop(ctx, t, 0.12, 'sine', 620, 1650, 0.05);
      } else if (kind === 'block') {
        toneDrop(ctx, t, 0.18, 'triangle', 380, 120, 0.22, true);
        toneDrop(ctx, t, 0.22, 'sine', 960, 820, 0.07);
        noiseBurst(ctx, t, 0.08, 'bandpass', 1200, 450, 2.0, 0.18);
      } else if (kind === 'hit') {
        toneDrop(ctx, t, 0.22, 'sine', 115, 32, 0.36, true);
        noiseBurst(ctx, t, 0.12, 'lowpass', 650, 120, 1.0, 0.26, true);
      } else if (kind === 'finish') {
        noiseBurst(ctx, t, 0.10, 'bandpass', 2000, 400, 1.2, 0.35, true);
        toneDrop(ctx, t, 0.72, 'sine', 105, 19, 0.46, true);
        noiseBurst(ctx, t + 0.05, 0.50, 'lowpass', 850, 90, 1.0, 0.22);
      }
    } catch (e) {}
  }, delayMs);
}

playAnimeSfx('__SFX_1__', 0);
playAnimeSfx('__SFX_2__', 260);
</script>
</body></html>"""

def _build_vfx_svg(vfx_type: str, accent: str) -> str:
    if vfx_type == "slash":
        return f"""<svg viewBox="0 0 150 150" class="vfx-layer">
          <path d="M14,130 Q72,18 140,14" fill="none" stroke="{accent}" stroke-width="13" stroke-linecap="round" class="vfx-slash-arc"/>
          <path d="M22,126 Q74,26 138,18" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round" class="vfx-slash-arc"/>
        </svg>"""
    if vfx_type == "magic":
        return """<svg viewBox="0 0 150 150" class="vfx-layer">
          <g class="vfx-magic-ring">
            <circle cx="75" cy="75" r="48" fill="none" stroke="#00f0ff" stroke-width="5" stroke-dasharray="14 8"/>
            <polygon points="75,20 122,102 28,102" fill="none" stroke="#b84dff" stroke-width="4"/>
            <circle cx="75" cy="75" r="18" fill="rgba(0,240,255,.45)"/>
          </g>
        </svg>"""
    if vfx_type == "parry":
        return """<svg viewBox="0 0 150 150" class="vfx-layer" style="right:auto;left:18%">
          <g class="vfx-magic-ring">
            <polygon points="75,6 88,58 144,75 88,92 75,144 62,92 6,75 62,58" fill="#ffe484" stroke="#ffffff" stroke-width="3"/>
          </g>
        </svg>"""
    if vfx_type == "ult":
        return f"""<svg viewBox="0 0 150 150" class="vfx-layer">
          <g class="vfx-magic-ring">
            <circle cx="75" cy="75" r="56" fill="none" stroke="{accent}" stroke-width="8"/>
            <path d="M10,136 L140,12 M16,16 L134,134" stroke="#ffffff" stroke-width="8" stroke-linecap="round"/>
          </g>
        </svg>"""
    return ""

def render_arena(enemy):
    ss = st.session_state
    c = CLASSES[ss.hero_class]
    fl = max(1, min(5, ss.floor))
    t = FLOOR_THEMES[fl]
    display_enemy = enemy or ss.get('dying_enemy')

    hero_cur_pct  = max(0.0, min(100.0, (ss.hp / ss.max_hp) * 100))
    prev_h_hp     = ss.get('arena_prev_hero_hp')
    hero_prev_pct = max(hero_cur_pct, min(100.0, (prev_h_hp / ss.max_hp) * 100)) if prev_h_hp is not None else hero_cur_pct

    enemy_cur_pct = enemy_prev_pct = 0.0
    enemy_hud_html = '<div class="hud-side"></div>'
    enemy_sprite_html = ""

    if display_enemy:
        ehp_cur = max(0, display_enemy['hp'])
        ehp_max = display_enemy['max_hp']
        enemy_cur_pct = (ehp_cur / ehp_max) * 100
        prev_e_hp = ss.get('arena_prev_enemy_hp')
        enemy_prev_pct = max(enemy_cur_pct, min(100.0, (prev_e_hp / ehp_max) * 100)) if prev_e_hp is not None else enemy_cur_pct

        parts = display_enemy['name'].split(' ', 1)
        ename = parts[1] if len(parts) > 1 else parts[0]

        enemy_hud_html = f"""
        <div class="hud-side">
          <div class="hud-meta">
            <span class="hud-nums">{ehp_cur}/{ehp_max}</span>
            <span class="hud-name-e">{ename}</span>
          </div>
          <div class="hp-track">
            <div class="hp-delay" id="eDelay" style="width:{enemy_prev_pct:.1f}%"></div>
            <div class="hp-real enemy-real" style="width:{enemy_cur_pct:.1f}%"></div>
          </div>
        </div>"""

        boss_aura = ""
        if display_enemy.get("phase2") or display_enemy.get("is_boss"):
            boss_aura = '<div class="aura-ring aura-boss"></div><div class="menacing" style="left:auto;right:-8px;color:#ff1e42">ゴゴゴ</div>'

        enemy_sprite_html = f"""
        <div class="char-wrap enemy-wrap">
          {boss_aura}
          <div class="char-inner">{_enemy_svg(display_enemy['name'])}</div>
          <div class="char-tag" style="color:#ff4757">{ename}</div>
        </div>"""

    hero_aura_on = (ss.overdrive >= 100) or (ss.hero_class == "Berserker" and hero_cur_pct < 25)
    hero_aura_html = '<div class="aura-ring aura-hero"></div><div class="menacing">ゴゴゴ</div>' if hero_aura_on else ""
    danger_html = '<div class="danger-vignette"></div>' if (0 < hero_cur_pct < 25) else ""

    arena_classes = [ss.get('arena_anim', '')]
    if ss.get('arena_impact'):
        arena_classes.append("has-impact")
    vfx_type = ss.get('arena_vfx', '')
    if vfx_type == "ult":
        arena_classes.append("vfx-ult")

    vfx_html = _build_vfx_svg(vfx_type, c["color"])
    interior_svg = _build_castle_interior_svg(fl, t)
    jp_sfx = ss.get('arena_jp_sfx', '')
    jp_sfx_html = f'<div class="jp-sfx">{jp_sfx}</div>' if jp_sfx else ""

    dmg_html = ""
    if ss.get('arena_dmg_enemy') is not None:
        dcol = "#00f0ff" if "magic" in ss.get('arena_dmg_kind', '') else "#ffe484"
        dmg_html += f'<div class="dmg-num" style="right:17%;bottom:136px;color:{dcol}">-{ss.arena_dmg_enemy}</div>'
    if ss.get('arena_dmg_hero') is not None:
        dmg_html += f'<div class="dmg-num" style="left:17%;bottom:136px;color:#ff1e42">-{ss.arena_dmg_hero}</div>'

    callout = ss.get('arena_callout', '')
    callout_html = f'<div class="callout-pop">{callout}</div>' if callout else ""

    cutin = ss.get('arena_cutin')
    cutin_color = "#ff1e42"
    cutin_html = ""
    if cutin:
        ctitle, csub, cutin_color = cutin
        cutin_html = f'<div class="cutin-bar"><div class="cutin-jp">{csub}</div><div class="cutin-title">{ctitle}</div></div>'

    html = (ARENA_TEMPLATE
        .replace("__ARENA_CLASSES__", " ".join(x for x in arena_classes if x))
        .replace("__FLOOR_ACCENT__", t["floor_accent"])
        .replace("__INTERIOR_SVG__", interior_svg)
        .replace("__HERO_AURA__", c["color"])
        .replace("__HERO_COLOR__", c["color"])
        .replace("__HERO_NAME__", ss.hero_class)
        .replace("__HERO_HP_TEXT__", f"{ss.hp}/{ss.max_hp}")
        .replace("__HERO_PREV_PCT__", f"{hero_prev_pct:.1f}")
        .replace("__HERO_CUR_PCT__", f"{hero_cur_pct:.1f}")
        .replace("__ENEMY_CUR_PCT__", f"{enemy_cur_pct:.1f}")
        .replace("__HERO_SVG__", HERO_SVGS[ss.hero_class])
        .replace("__HERO_AURA_HTML__", hero_aura_html)
        .replace("__DANGER_HTML__", danger_html)
        .replace("__ENEMY_HUD_HTML__", enemy_hud_html)
        .replace("__ENEMY_SPRITE_HTML__", enemy_sprite_html)
        .replace("__VFX_HTML__", vfx_html)
        .replace("__JP_SFX_HTML__", jp_sfx_html)
        .replace("__DMG_HTML__", dmg_html)
        .replace("__CALLOUT_HTML__", callout_html)
        .replace("__CUTIN_HTML__", cutin_html)
        .replace("__CUTIN_COLOR__", cutin_color)
        .replace("__SFX_1__", ss.get('arena_sfx', ''))
        .replace("__SFX_2__", ss.get('arena_sfx2', ''))
    )

    components.html(html, height=296, scrolling=False)

    ss.arena_anim = ANIM_NONE
    ss.arena_dmg_hero = None
    ss.arena_dmg_enemy = None
    ss.arena_dmg_kind = ""
    ss.arena_impact = False
    ss.arena_vfx = ""
    ss.arena_sfx = ""
    ss.arena_sfx2 = ""
    ss.arena_jp_sfx = ""
    ss.arena_callout = ""
    ss.arena_cutin = None
    ss.arena_prev_hero_hp = None
    ss.arena_prev_enemy_hp = None
    if not enemy:
        ss['dying_enemy'] = None


# ============================================================
# TELAS: MENU (SEM CENÁRIO LATERAL — APENAS NOS NÍVEIS)
# ============================================================
def render_ranking_and_stats():
    summary, per_class = get_global_stats()
    total_runs = summary.get("total_runs", 0) or 0
    victories  = summary.get("victories", 0) or 0
    win_rate   = (victories / total_runs * 100) if total_runs > 0 else 0.0
    best_score = f"{summary['best_score']:.1f}" if summary.get("best_score") is not None else "—"

    st.markdown(f"""
<div class="kpi-grid">
  <div class="kpi-box"><div class="kpi-val">{total_runs}</div><div class="kpi-lbl">Partidas</div></div>
  <div class="kpi-box"><div class="kpi-val">{victories}</div><div class="kpi-lbl">Vitórias</div></div>
  <div class="kpi-box"><div class="kpi-val">{win_rate:.0f}%</div><div class="kpi-lbl">Taxa Vitória</div></div>
  <div class="kpi-box"><div class="kpi-val">{best_score}</div><div class="kpi-lbl">Recorde (Ajust.)</div></div>
</div>""", unsafe_allow_html=True)

    st.markdown("<div class='section-hdr'>🏆 Hall dos Campeões — Menor Nº de Golpes</div>", unsafe_allow_html=True)
    c_filter = st.radio(
        "Filtrar Ranking por Classe",
        ["Todas", "Guerreiro", "Mago", "Berserker", "Assassino"],
        horizontal=True,
        label_visibility="collapsed",
        key="rank_filter"
    )
    rows = get_ranking(class_filter=c_filter, limit=10)

    if not rows:
        st.markdown("""
<div class="manga-card" style="text-align:center;color:#a89ab5;font-size:.86rem">
  ⚔️ Nenhum guerreiro conquistou os 5 andares ainda neste filtro.<br>
  <b>Seja o primeiro a cravar seu nome no Top 1!</b>
</div>""", unsafe_allow_html=True)
    else:
        medals = {1: "🥇", 2: "🥈", 3: "🥉"}
        body_html = ""
        for idx, r in enumerate(rows, start=1):
            cls_info = CLASSES.get(r["hero_class"], {})
            icon = cls_info.get("icon", "⚔️")
            tr_cls = f"top{idx}" if idx <= 3 else ""
            pos = medals.get(idx, f"#{idx}")
            body_html += (
                f"<tr class='{tr_cls}'>"
                f"<td>{pos}</td>"
                f"<td>{r['player_name']}</td>"
                f"<td>{icon} {r['hero_class']}</td>"
                f"<td><span class='score-pill'>{r['adjusted_hits']:.1f}</span></td>"
                f"<td>{r['hits_used']}</td>"
                f"<td>✨ {r['relics_count']}</td>"
                f"<td style='color:#9a8da3;font-size:.74rem'>{r['created_at']}</td>"
                f"</tr>"
            )
        st.markdown(f"""
<table class="rank-table">
  <thead>
    <tr>
      <th>#</th><th>Lutador</th><th>Classe</th><th>Score Ajust.</th><th>Golpes</th><th>Relíquias</th><th>Data</th>
    </tr>
  </thead>
  <tbody>{body_html}</tbody>
</table>""", unsafe_allow_html=True)

    st.markdown("<div class='section-hdr' style='margin-top:14px'>📊 Desempenho por Linhagem</div>", unsafe_allow_html=True)
    ccols = st.columns(4)
    for idx, (cname, cdata) in enumerate(CLASSES.items()):
        st_row = per_class.get(cname, {})
        c_runs = st_row.get("runs", 0) or 0
        c_wins = st_row.get("wins", 0) or 0
        c_best = f"{st_row['best_hits']}g" if st_row.get("best_hits") is not None else "—"
        with ccols[idx]:
            st.markdown(f"""
<div class="kpi-box" style="border-top-color:{cdata['color']}">
  <div style="font-size:.82rem;font-weight:700;color:{cdata['color']}">{cdata['icon']} {cname}</div>
  <div style="font-size:.76rem;color:#fff;margin-top:3px">{c_wins}V / {c_runs}P</div>
  <div style="font-size:.7rem;color:#9a8da3">Melhor: {c_best}</div>
  <div style="font-size:.68rem;color:#00f0ff">Peso: {cdata['rank_weight']:.2f}x</div>
</div>""", unsafe_allow_html=True)

    st.markdown("""
<div class="balance-note">
  <b>⚖️ Como funciona o Ranking Justo:</b> Cada ação em combate conta <b>+1 golpe</b>. Ao zerar os 5 andares,
  calculamos <b>Score Ajustado = Golpes Reais × Peso da Classe</b> (Guerreiro 0.82x · Assassino 0.95x · Berserker 1.00x · Mago 1.08x).
  <b>Quanto menor o Score Ajustado, maior sua posição no Top 10!</b>
</div>""", unsafe_allow_html=True)


def render_menu():
    st.markdown("<div class='castle-title'>Dark Castle</div>", unsafe_allow_html=True)
    st.markdown("<div class='castle-jp'>黒城覚醒 · ASCENSÃO v5.0</div>", unsafe_allow_html=True)
    render_audio_bar()

    tab_play, tab_rank = st.tabs(["⚔️ ESCOLHER LUTADOR", "🏆 RANKING & ESTATÍSTICAS"])

    with tab_play:
        st.markdown("""
<div class="lore-card">
  <span class="lore-title">📜 A ARENA DA LUA DE SANGUE</span>
  Cinco andares. Cinco chefes despertos. Vença o castelo com o <b>menor número de golpes</b>
  para cravar seu nome no topo do Ranking Mundial.
</div>""", unsafe_allow_html=True)

        player_name = st.text_input(
            "🪪 NOME DO LUTADOR (PARA O RANKING)",
            value=st.session_state.get("player_name", ""),
            placeholder="Ex: BakiHanma, Gustavo, ReiDasSombras...",
            max_chars=22,
            key="menu_player_name"
        )
        st.session_state.player_name = player_name

        st.markdown("<div class='section-hdr'>Escolha sua linhagem</div>", unsafe_allow_html=True)
        _, per_class = get_global_stats()
        cols = st.columns(2)
        for idx, (name, data) in enumerate(CLASSES.items()):
            c_stat = per_class.get(name, {})
            best_str = f"Recorde: {c_stat['best_hits']} golpes" if c_stat.get("best_hits") else "Sem vitórias ainda"
            with cols[idx % 2]:
                st.markdown(
                    f'<div class="manga-card" style="border-left:4px solid {data["color"]}">'
                    f'<div style="display:flex;justify-content:space-between;align-items:center">'
                    f'<div class="class-name">{data["icon"]} {name}</div>'
                    f'<span style="font-family:Noto Sans JP,sans-serif;font-size:.75rem;color:{data["color"]}">{data["jp"]}</span>'
                    f'</div>'
                    f'<div class="class-desc">{data["desc"]}</div>'
                    f'{build_stat_bars(data["stats"])}'
                    f'<div class="class-meta-mini">⚖️ Peso Ranking: <b>{data["rank_weight"]:.2f}x</b> · 🏆 {best_str}</div>'
                    f'</div>',
                    unsafe_allow_html=True
                )
                if st.button(f"{data['icon']} Jogar como {name}", key=f"start_{name}"):
                    start_game(name, player_name)

    with tab_rank:
        render_ranking_and_stats()


# ============================================================
# HUD, EVENTOS E RELÍQUIAS
# ============================================================
def render_hero_panel():
    ss = st.session_state
    hp_pct = ss.hp / ss.max_hp
    mp_pct = ss.mana / ss.max_mana
    od_pct = ss.overdrive / 100.0
    is_fury = ss.hero_class == "Berserker" and hp_pct < 0.25
    w_col = rarity_color(ss.weapon.get('rarity', 'comum'))
    a_col = rarity_color(ss.armor.get('rarity', 'comum'))
    adj_now = calc_adjusted_hits(ss.hits_used, ss.hero_class)

    badges = ""
    if is_fury:                          badges += ' <span class="fury-badge">⚡ FÚRIA</span>'
    if ss.hero_status.get("next_crit"):  badges += '<span class="buff-badge">👁️ PRÓX. CRIT</span>'
    if ss.hero_status.get("free_skill"): badges += '<span class="buff-badge">🌌 SEM CUSTO</span>'
    if ss.hero_status.get("bleed", 0):   badges += f'<span class="status-chip st-bleed">🩸 {ss.hero_status["bleed"]}t</span>'

    relic_html = ""
    if ss.relics:
        pills = "".join(f'<span class="relic-pill" title="{r["desc"]}">{r["icon"]} {r["name"]}</span>' for r in ss.relics)
        relic_html = f'<div class="relic-strip">{pills}</div>'

    atk_extra = f" (+{ss.bonus_atk})" if ss.bonus_atk else ""
    def_extra = f" (+{ss.bonus_def})" if ss.bonus_def else ""
    low_cls = "low-hp" if hp_pct < 0.25 else ""

    st.markdown(f"""
<div class="hero-hud {low_cls}">
  <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px;margin-bottom:8px">
    <span class="hero-name">{CLASSES[ss.hero_class]['icon']} {ss.player_name} · {ss.hero_class.upper()} {badges}</span>
    <div>
      <span class="hits-pill" title="Score Ajustado no Ranking">🥊 {ss.hits_used} GOLPES ({adj_now:.1f})</span>
      <span class="hero-gold">💰 {ss.gold}G</span>
    </div>
  </div>
  <div class="stat-row"><span class="stat-label">❤️ VIDA</span>{render_bar(hp_pct,'hp')}<span class="stat-val">{ss.hp}/{ss.max_hp}</span></div>
  <div class="stat-row"><span class="stat-label">🔮 MANA</span>{render_bar(mp_pct,'mp')}<span class="stat-val">{ss.mana}/{ss.max_mana}</span></div>
  <div class="stat-row"><span class="stat-label">⚡ DESPERTAR</span>{render_bar(od_pct,'od')}<span class="stat-val">{ss.overdrive}%</span></div>
  <div class="equip-row">
    <span>⚔️ <span class="equip-val" style="color:{w_col}">{ss.weapon['name']} +{ss.weapon['atk']}{atk_extra}</span></span>
    <span>🛡️ <span class="equip-val" style="color:{a_col}">{ss.armor['name']} +{ss.armor['def']}{def_extra}</span></span>
    <span style="margin-left:auto">🏆 {ss.total_kills} abates</span>
  </div>
  {relic_html}
</div>""", unsafe_allow_html=True)

def render_relic_selector():
    ss = st.session_state
    st.markdown("""
<div class="manga-card event">
  <div class="class-name" style="color:#e2a8ff">✨ RELÍQUIA DO ANDAR CONQUISTADA</div>
  <div class="class-desc" style="margin:0">Escolha 1 artefato para evoluir sua build nos próximos andares:</div>
</div>""", unsafe_allow_html=True)

    cols = st.columns(len(ss.pending_relic_choices))
    for idx, relic in enumerate(ss.pending_relic_choices):
        with cols[idx]:
            st.markdown(f"""
<div class="manga-card rare" style="min-height:118px">
  <div class="class-name" style="font-size:.82rem">{relic['icon']} {relic['name']}</div>
  <div class="class-desc" style="margin:0">{relic['desc']}</div>
</div>""", unsafe_allow_html=True)
            if st.button("Escolher", key=f"pick_relic_{relic['id']}"):
                ss.relics.append(relic)
                if relic["id"] == "coracao_ferro":
                    ss.max_hp += 35; ss.hp += 35; ss.bonus_def += 6
                log(f"✨ Relíquia adquirida: {relic['name']}!", "ult")
                ss.pending_relic_choices = []
                st.rerun()

def spawn_random_event() -> dict:
    return random.choice([
        {"id": "altar", "title": "🩸 Altar de Sangue",
         "desc": "Uma estátua antiga pulsa exigindo vitalidade em troca de poder permanente."},
        {"id": "campfire", "title": "🔥 Fogueira Sombria",
         "desc": "Brasas pálidas queimam em silêncio. Um raro momento de paz dentro do castelo."},
        {"id": "smith", "title": "⚒️ Ferreiro Amaldiçoado",
         "desc": "Um espectro bate o martelo na bigorna, oferecendo temperar sua arma."},
    ])

def render_event_card():
    ss = st.session_state
    ev = ss.active_event
    st.markdown(f"""
<div class="manga-card event">
  <div class="class-name" style="color:#e2a8ff">{ev['title']}</div>
  <div class="class-desc" style="margin:0">{ev['desc']}</div>
</div>""", unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    if ev["id"] == "altar":
        hp_cost = max(10, int(ss.max_hp * 0.20))
        with c1:
            if st.button(f"🩸 Sacrificar {hp_cost} HP (+7 ATK perm.)", key="ev_altar_1"):
                ss.hp = max(1, ss.hp - hp_cost); ss.bonus_atk += 7
                log(f"🩸 Pacto aceito: -{hp_cost} HP por +7 ATK permanente!", "ult")
                ss.active_event = None; st.rerun()
        with c2:
            if st.button("🚶 Ignorar e seguir", key="ev_altar_2"):
                ss.active_event = None; st.rerun()

    elif ev["id"] == "campfire":
        with c1:
            if st.button("❤️ Descansar (+40% HP)", key="ev_camp_1"):
                heal = int(ss.max_hp * 0.40); ss.hp = min(ss.max_hp, ss.hp + heal)
                log(f"🔥 Descanso na fogueira: +{heal} HP.", "level")
                ss.active_event = None; st.rerun()
        with c2:
            if st.button("⚡ Meditar (100% Mana + 40% Despertar)", key="ev_camp_2"):
                ss.mana = ss.max_mana; add_overdrive(40)
                log("⚡ Meditação: Mana cheia e Despertar carregado!", "magic")
                ss.active_event = None; st.rerun()

    elif ev["id"] == "smith":
        with c1:
            if st.button("⚒️ Temperar Arma (+8 ATK por 75G)", key="ev_smith_1"):
                if ss.gold >= 75:
                    ss.gold -= 75; ss.bonus_atk += 8
                    log("⚒️ Arma temperada (+8 ATK permanente)!", "loot")
                    ss.active_event = None; st.rerun()
                else:
                    st.warning("Ouro insuficiente (precisa de 75G)!")
        with c2:
            if st.button("🚶 Recusar", key="ev_smith_2"):
                ss.active_event = None; st.rerun()


# ============================================================
# ABAS: COMBATE, MOCHILA E MERCADO
# ============================================================
def render_combat():
    ss = st.session_state
    if ss.pending_relic_choices:
        render_relic_selector()
        return
    if ss.active_event:
        render_event_card()
        return

    lore = LORE_PER_FLOOR.get(ss.floor, "")
    if lore:
        st.markdown(f'<div style="font-size:.82rem;color:#9d8fb0;border-left:3px solid var(--crimson);padding-left:10px;margin-bottom:10px">{lore}</div>', unsafe_allow_html=True)

    prog = ss.kills / ss.kills_needed
    next_is_boss = (ss.kills == ss.kills_needed - 1) and not ss.enemy
    boss_hint = " · 🔥 CHEFE À FRENTE!" if next_is_boss else ""
    st.markdown(f"""
<div style="margin-bottom:10px">
  <div style="font-size:.76rem;font-weight:700;color:#b8a7c7;letter-spacing:.08em;margin-bottom:4px">
    PROGRESSO DO ANDAR — {ss.kills}/{ss.kills_needed} ABATES{boss_hint}
  </div>
  <div class="bar-wrap" style="height:8px">
    <div style="width:{prog*100:.0f}%;height:100%;background:linear-gradient(90deg,#00b894,#00ff88)"></div>
  </div>
</div>""", unsafe_allow_html=True)

    if ss.enemy:
        en = ss.enemy
        render_arena(en)

        pips = "🔶" * en["posture"] + "⚪" * (en["max_posture"] - en["posture"])
        chips = ""
        if en.get("stunned"):              chips += '<span class="status-chip st-stun">⭐ ATORDOADO</span>'
        if en["status"]["vulnerable"] > 0: chips += f'<span class="status-chip st-vuln">💥 VULNERÁVEL {en["status"]["vulnerable"]}t</span>'
        if en["status"]["bleed"] > 0:      chips += f'<span class="status-chip st-bleed">🩸 SANGRAMENTO {en["status"]["bleed"]}t</span>'
        if en["status"]["burn"] > 0:       chips += f'<span class="status-chip st-burn">🔥 QUEIMADURA {en["status"]["burn"]}t</span>'
        if en["status"]["poison"] > 0:     chips += f'<span class="status-chip st-poison">☠️ VENENO {en["status"]["poison"]}t</span>'
        if en["status"]["shield"] > 0:     chips += '<span class="status-chip" style="border-color:#00f0ff;color:#00f0ff">🛡️ ESCUDO</span>'

        boss_badge = '<span class="boss-tag">👑 BOSS FASE 2</span>' if en.get("phase2") else ('<span class="boss-tag">👑 CHEFE</span>' if en.get("is_boss") else "")
        intent = en["intent"]
        intent_text = "😵 Sem ação (Atordoado)" if en.get("stunned") else intent["label"]
        intent_cls = "intent-normal" if en.get("stunned") else intent["cls"]

        st.markdown(f"""
<div class="enemy-stats-bar">
  <div class="enemy-top-line">
    <b>{en['name']}</b> {boss_badge}
    <span>❤️ {max(0, en['hp'])}/{en['max_hp']}</span>
    <span>⚔️ {en['atk']} ATK</span>
    <span style="margin-left:auto">Postura: {pips}</span>
  </div>
  {f'<div style="margin-bottom:6px">{chips}</div>' if chips else ''}
  <div class="enemy-intent-box">
    <span>PRÓXIMA AÇÃO INIMIGA:</span>
    <span class="{intent_cls}">{intent_text}</span>
  </div>
</div>""", unsafe_allow_html=True)

        c = CLASSES[ss.hero_class]
        skill_cost = 0 if ss.hero_status.get("free_skill") else c["skill_cost"]
        ult_ready = ss.overdrive >= 100

        b1, b2 = st.columns(2)
        with b1:
            st.markdown('<div class="btn-atk">', unsafe_allow_html=True)
            if st.button("⚔️ ATACAR (+10 Mana)", key="btn_attack"):
                execute_turn("attack")
            st.markdown('</div>', unsafe_allow_html=True)
        with b2:
            st.markdown('<div class="btn-skill">', unsafe_allow_html=True)
            if st.button(f"✨ {c['skill_name']} ({skill_cost} Mana)", key="btn_skill"):
                execute_turn("skill")
            st.markdown('</div>', unsafe_allow_html=True)

        b3, b4 = st.columns(2)
        with b3:
            parry_hint = " [PARRY!]" if (not en.get("stunned") and intent["type"] == "heavy") else ""
            st.markdown('<div class="btn-def">', unsafe_allow_html=True)
            if st.button(f"🛡️ DEFENDER{parry_hint}", key="btn_defend"):
                execute_turn("defend")
            st.markdown('</div>', unsafe_allow_html=True)
        with b4:
            ult_label = f"⚡ {c['ult_name']} (PRONTA!)" if ult_ready else f"⚡ DESPERTAR ({ss.overdrive}%)"
            wrap_cls = "btn-ult-ready" if ult_ready else ""
            st.markdown(f'<div class="{wrap_cls}">', unsafe_allow_html=True)
            if st.button(ult_label, key="btn_ult", disabled=not ult_ready):
                execute_turn("ultimate")
            st.markdown('</div>', unsafe_allow_html=True)

        st.markdown(f'<div class="skill-hint">💡 <b>{c["skill_name"]}:</b> {c["skill_desc"]}</div>', unsafe_allow_html=True)

    else:
        render_arena(None)
        btn_lbl = "👑 ENFRENTAR O CHEFE DO ANDAR" if next_is_boss else "👣 EXPLORAR A SALA"
        if st.button(btn_lbl, key="btn_explore"):
            if next_is_boss:
                ss.enemy = spawn_enemy(ss.floor, is_boss=True)
                ss.arena_impact = True
                ss.arena_sfx = "ult"
                ss.arena_jp_sfx = "ゴゴゴ!!"
                ss.arena_cutin = (f"CHEFE DO ANDAR {ss.floor}!", "強敵出現 · AMEAÇA EXTREMA", "#ff1e42")
                log(f"👑 {ss.enemy['name']} bloqueia a escada para o próximo andar!", "ult")
            else:
                roll = random.random()
                if roll < 0.55:
                    ss.enemy = spawn_enemy(ss.floor, is_boss=False)
                    log(f"⚠️ {ss.enemy['name']} surge das sombras!", "crit")
                elif roll < 0.80:
                    ss.active_event = spawn_random_event()
                    log(f"🕯️ Evento encontrado: {ss.active_event['title']}!", "magic")
                else:
                    gain = 40 + ss.floor * 12 + random.randint(0, 20)
                    ss.gold += gain; ss.gold_earned += gain
                    log(f"🎁 Baú encontrado! +{gain}G", "loot")
                    if random.random() < 0.25:
                        item = random.choice(generate_market())
                        item["price"] = 0
                        ss.inventory.append(item)
                        log(f"✨ Item encontrado no baú: {item['name']}!", "loot")
            st.rerun()

def render_inventory():
    ss = st.session_state
    st.markdown("<div class='section-hdr'>Itens Equipados</div>", unsafe_allow_html=True)
    w_col = rarity_color(ss.weapon.get('rarity','comum'))
    a_col = rarity_color(ss.armor.get('rarity','comum'))
    st.markdown(f"""
<div class="manga-card inv-item"><span style="font-size:1.3rem">⚔️</span>
  <div><div class="inv-name" style="color:{w_col}">{ss.weapon['name']}</div>
    <div class="inv-attr">+{ss.weapon['atk']} ATK · {ss.weapon.get('rarity','comum').upper()}</div></div></div>
<div class="manga-card inv-item"><span style="font-size:1.3rem">🛡️</span>
  <div><div class="inv-name" style="color:{a_col}">{ss.armor['name']}</div>
    <div class="inv-attr">+{ss.armor['def']} DEF · {ss.armor.get('rarity','comum').upper()}</div></div></div>""", unsafe_allow_html=True)

    if ss.relics:
        st.markdown("<div class='section-hdr' style='margin-top:12px'>Relíquias Ativas</div>", unsafe_allow_html=True)
        for r in ss.relics:
            st.markdown(f'<div class="manga-card rare inv-item"><span>{r["icon"]}</span><div><div class="inv-name">{r["name"]}</div><div class="inv-attr">{r["desc"]}</div></div></div>', unsafe_allow_html=True)

    st.markdown("<div class='section-hdr' style='margin-top:12px'>Mochila</div>", unsafe_allow_html=True)
    if not ss.inventory:
        st.markdown('<div style="color:#7a688a;font-size:.86rem;padding:8px 0">— Mochila vazia —</div>', unsafe_allow_html=True)
        return

    for i, item in enumerate(ss.inventory):
        r = item.get('rarity','comum')
        col = rarity_color(r)
        attr = f"+{item['atk']} ATK" if item['type']=='weapon' else f"+{item['def']} DEF"
        icon = "⚔️" if item['type']=='weapon' else "🛡️"
        rare_c = "rare" if r in ('raro','lendário') else ""
        st.markdown(f"""
<div class="manga-card {rare_c} inv-item"><span style="font-size:1.2rem">{icon}</span>
  <div style="flex:1"><div class="inv-name" style="color:{col}">{item['name']}</div>
    <div class="inv-attr">{attr} · {r.upper()}</div></div>
  <div class="price-tag">⚖️ {item.get('value',0)}G</div></div>""", unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            if st.button("Equipar", key=f"equip_{i}"):
                old = ss[item['type']]; ss[item['type']] = item; ss.inventory[i] = old
                log(f"🔄 Equipou: {item['name']}!", ""); st.rerun()
        with c2:
            sv = item.get('value', 10)
            if st.button(f"Vender +{sv}G", key=f"sell_inv_{i}"):
                ss.gold += sv; ss.inventory.pop(i)
                log(f"💰 Vendeu {item['name']} por {sv}G", "loot"); st.rerun()

def render_market():
    ss = st.session_state
    if not ss.market_stock:
        ss.market_stock = generate_market()

    st.markdown("<div class='section-hdr'>Poções</div>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        if st.button("❤️ Vida +60 HP (40G)", key="pot_hp"):
            if ss.gold >= 40:
                ss.gold -= 40; healed = min(ss.max_hp, ss.hp+60)-ss.hp; ss.hp += healed
                log(f"❤️ Poção de vida: +{healed} HP", "loot"); st.rerun()
            else: st.warning("Ouro insuficiente!")
    with c2:
        if st.button("🔮 Mana +50 (40G)", key="pot_mp"):
            if ss.gold >= 40:
                ss.gold -= 40; restored = min(ss.max_mana, ss.mana+50)-ss.mana; ss.mana += restored
                log(f"🔮 Poção de mana: +{restored} Mana", "magic"); st.rerun()
            else: st.warning("Ouro insuficiente!")

    st.markdown("<div class='section-hdr' style='margin-top:14px'>Equipamentos</div>", unsafe_allow_html=True)
    for i, item in enumerate(ss.market_stock):
        r = item.get('rarity','comum')
        col = rarity_color(r)
        attr = f"+{item['atk']} ATK" if item['type']=='weapon' else f"+{item['def']} DEF"
        icon = "⚔️" if item['type']=='weapon' else "🛡️"
        rare_c = "rare" if r in ('raro','lendário') else ""
        badge = f'<span style="background:{col};color:#000;font-size:.66rem;padding:1px 7px;font-weight:700;margin-left:6px">{r.upper()}</span>' if r != "comum" else ""
        st.markdown(f"""
<div class="manga-card {rare_c}">
  <div style="display:flex;justify-content:space-between;align-items:center">
    <div class="inv-name" style="color:{col}">{icon} {item['name']}{badge}</div>
    <div class="price-tag">💰 {item['price']}G</div>
  </div><div class="inv-attr" style="margin-top:4px">{attr}</div></div>""", unsafe_allow_html=True)
        if st.button(f"Comprar {item['name']}", key=f"buy_{i}"):
            if ss.gold >= item['price']:
                ss.gold -= item['price']; ss.inventory.append(dict(item)); ss.market_stock.pop(i)
                log(f"🛒 Comprou: {item['name']}!", "loot")
                if not ss.market_stock: ss.market_stock = generate_market()
                st.rerun()
            else: st.warning("Ouro insuficiente!")

def render_log():
    lines = st.session_state.log[:7]
    items = "".join(f'<div class="log-line {e.get("kind","")}">[{e["t"]}] {e["msg"]}</div>' for e in lines)
    st.markdown(f'<div class="log-wrap">{items}</div>', unsafe_allow_html=True)

def render_game():
    ss = st.session_state
    fl = max(1, min(5, ss.floor))
    zone_name = FLOOR_THEMES[fl]["zone"]
    render_side_scenery(fl)
    render_audio_bar()
    st.markdown(
        f'<div class="floor-wrapper">'
        f'<div class="floor-badge"><span>⚔️ ANDAR {ss.floor}</span>'
        f'<span class="floor-jp-tag">第{ss.floor}階層</span></div>'
        f'<div class="floor-zone-sub">{zone_name}</div>'
        f'</div>',
        unsafe_allow_html=True
    )
    render_hero_panel()
    tab_c, tab_i, tab_m = st.tabs(["⚔️ COMBATE", "🎒 MOCHILA", "🛒 MERCADO"])
    with tab_c: render_combat()
    with tab_i: render_inventory()
    with tab_m: render_market()
    render_log()

def render_gameover():
    ss = st.session_state
    render_audio_bar()
    ss.arena_anim = ANIM_HERO_DEATH
    render_arena(None)
    st.markdown(f"""
<div class="gameover-wrap">
  <div class="gameover-title">DERROTA</div>
  <div style="color:#a88da8;font-size:.92rem;margin:6px 0 14px">敗北 · O castelo devorou mais uma alma.</div>
  <div class="gameover-stats">
    <div>🪪 Lutador: <b style="color:var(--gold-lt)">{ss.player_name}</b></div>
    <div>🧙 Classe: <b style="color:var(--gold-lt)">{ss.hero_class}</b></div>
    <div>🏰 Andar alcançado: <b style="color:var(--gold-lt)">{ss.floor}/5</b></div>
    <div>🥊 Golpes desferidos: <b style="color:var(--gold-lt)">{ss.hits_used}</b></div>
    <div>⚔️ Inimigos abatidos: <b style="color:var(--gold-lt)">{ss.total_kills}</b></div>
    <div>✨ Relíquias coletadas: <b style="color:var(--gold-lt)">{len(ss.relics)}</b></div>
  </div>
</div>""", unsafe_allow_html=True)
    if st.button("🔄 VOLTAR AO MENU & RANKING"):
        reset_to_menu(); st.rerun()

def render_victory():
    ss = st.session_state
    render_audio_bar()
    adj = calc_adjusted_hits(ss.hits_used, ss.hero_class)
    w   = CLASSES[ss.hero_class]["rank_weight"]
    st.markdown(f"""
<div class="gameover-wrap">
  <div class="gameover-title" style="color:#f5c542;text-shadow:4px 4px 0 #000,0 0 28px rgba(245,197,66,.8)">VITÓRIA!</div>
  <div style="color:#d4c094;font-size:.92rem;margin:6px 0 14px">完全制覇 · O Rei Eterno caiu! Sua marca foi gravada no Ranking.</div>
  <div class="gameover-stats" style="border-color:#f5c542">
    <div>🪪 Campeão: <b style="color:var(--gold-lt)">{ss.player_name}</b></div>
    <div>🧙 Classe: <b style="color:var(--gold-lt)">{ss.hero_class}</b> (Peso {w:.2f}x)</div>
    <div>🥊 Golpes Reais: <b style="color:var(--gold-lt)">{ss.hits_used}</b></div>
    <div>🏆 Score Ajustado: <b style="color:#00f0ff;font-size:1.15rem">{adj:.1f}</b></div>
    <div>⚔️ Inimigos abatidos: <b style="color:var(--gold-lt)">{ss.total_kills}</b></div>
    <div>✨ Relíquias coletadas: <b style="color:var(--gold-lt)">{len(ss.relics)}</b></div>
  </div>
</div>""", unsafe_allow_html=True)
    if st.button("🏆 VER RANKING E JOGAR NOVAMENTE"):
        reset_to_menu(); st.rerun()


# ============================================================
# ROUTER
# ============================================================
state = st.session_state.state
if   state == 'menu':        render_menu()
elif state == 'playing':     render_game()
elif state == 'player_dead': render_gameover()
elif state == 'victory':     render_victory()
