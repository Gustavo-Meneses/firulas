import streamlit as st
import streamlit.components.v1 as components
import random
import time

# ============================================================
# CONFIGURAÇÃO DA PÁGINA
# ============================================================
st.set_page_config(
    page_title="Dark Castle: Ascensão",
    page_icon="🏰",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ============================================================
# CSS — BASE DARK FANTASY (PRONTO PARA OVERHAUL ANIME NA V3)
# ============================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel+Decorative:wght@700;900&family=Cinzel:wght@400;600;700&family=UnifrakturMaguntia&display=swap');

:root {
  --gold:#c9a84c; --gold-lt:#f0d080; --red:#c0392b; --red-lt:#e74c3c;
  --blue:#2980b9; --cyan:#00e5ff; --green:#00ff88; --purple:#b366ff;
  --bg:#0a0608; --bg2:#120d10; --bg3:#1c1520; --border:#3a2a30;
  --text:#d4b896; --text-lt:#f0e0c8; --shadow:rgba(0,0,0,0.8);
}

html,body,[data-testid="stAppViewContainer"] {
  background-color:var(--bg) !important; color:var(--text); font-family:'Cinzel',serif;
}
[data-testid="stAppViewContainer"] {
  background-image:
    radial-gradient(ellipse 80% 60% at 50% 0%,rgba(100,20,20,.18) 0%,transparent 70%),
    repeating-linear-gradient(0deg,transparent,transparent 2px,rgba(255,255,255,.012) 2px,rgba(255,255,255,.012) 4px);
}
#MainMenu,footer,header,[data-testid="stToolbar"],
[data-testid="stDecoration"],[data-testid="stStatusWidget"]{display:none !important;}
[data-testid="block-container"]{padding:1.5rem 1rem 3rem;max-width:820px;margin:auto;}

.stTabs [data-baseweb="tab-list"]{gap:4px;background:var(--bg2);border-radius:8px;padding:4px;}
.stTabs [data-baseweb="tab"]{font-family:'Cinzel',serif;font-size:.78rem;letter-spacing:.08em;
  color:var(--text);background:transparent;border-radius:6px;padding:8px 14px;}
.stTabs [aria-selected="true"]{background:linear-gradient(135deg,#3a1a1a,#2a1020) !important;
  color:var(--gold) !important;box-shadow:inset 0 1px 0 rgba(201,168,76,.3),0 0 12px rgba(201,168,76,.15);}
.stTabs [data-baseweb="tab-panel"]{padding-top:1rem;}

div[data-testid="stButton"]>button{font-family:'Cinzel',serif !important;font-weight:700 !important;
  letter-spacing:.06em !important;text-transform:uppercase;font-size:.7rem !important;
  width:100% !important;padding:10px 8px !important;border-radius:6px !important;transition:all .15s ease !important;
  background:linear-gradient(180deg,#3a2a08 0%,#241a05 50%,#160f03 100%) !important;
  color:var(--gold-lt) !important;border:1px solid rgba(201,168,76,.3) !important;
  box-shadow:0 4px 0 #0a0601,0 5px 8px rgba(0,0,0,.6),inset 0 1px 0 rgba(201,168,76,.2) !important;}
div[data-testid="stButton"]>button:hover{transform:translateY(1px) !important;
  box-shadow:0 3px 0 #0a0601,0 4px 6px rgba(0,0,0,.6) !important;}
div[data-testid="stButton"]>button:disabled{opacity:.42 !important;cursor:not-allowed !important;transform:none !important;}
hr{border-color:var(--border) !important;margin:12px 0 !important;}

/* ── TITLE & FLOOR ── */
.castle-title{font-family:'UnifrakturMaguntia',cursive;font-size:clamp(2.6rem,8vw,4.8rem);
  text-align:center;line-height:1.1;margin:0 0 4px;
  background:linear-gradient(180deg,#f0d080 0%,#c9a84c 40%,#7a5a20 100%);
  -webkit-background-clip:text;-webkit-text-fill-color:transparent;
  filter:drop-shadow(0 2px 6px rgba(201,168,76,.5)) drop-shadow(0 4px 18px rgba(0,0,0,.9));letter-spacing:.04em;}
.castle-subtitle{font-family:'Cinzel',serif;font-size:.82rem;letter-spacing:.35em;
  text-transform:uppercase;color:#7a6040;text-align:center;margin-bottom:28px;}
.floor-3d{display:inline-block;font-family:'Cinzel Decorative',serif;font-size:1.05rem;
  font-weight:900;letter-spacing:.12em;text-transform:uppercase;color:#0a0608;
  background:linear-gradient(180deg,#f0d080 0%,#c9a84c 50%,#7a5a20 100%);
  padding:8px 28px;border-radius:40px;
  box-shadow:0 2px 0 #3a2a00,0 4px 0 #2a1a00,0 6px 0 #1a0a00,0 8px 0 rgba(0,0,0,.5),
             0 12px 24px rgba(0,0,0,.7),inset 0 1px 0 rgba(255,255,240,.5);
  transform:perspective(200px) rotateX(8deg);text-shadow:0 1px 2px rgba(255,255,200,.4);}
.floor-wrapper{text-align:center;margin-bottom:18px;}

/* ── HERO PANEL ── */
.hero-3d{background:linear-gradient(135deg,rgba(60,20,20,.95) 0%,rgba(25,12,18,.95) 100%);
  border:1px solid rgba(201,168,76,.3);border-radius:12px;padding:16px 18px;
  margin-bottom:14px;position:relative;overflow:hidden;
  box-shadow:0 1px 0 rgba(201,168,76,.2) inset,0 -1px 0 rgba(0,0,0,.6) inset,6px 6px 20px rgba(0,0,0,.7);}
.hero-name{font-family:'Cinzel Decorative',serif;font-size:.92rem;font-weight:700;
  letter-spacing:.08em;color:var(--gold-lt);text-shadow:0 0 12px rgba(201,168,76,.5);}
.hero-gold{font-family:'Cinzel',serif;font-weight:700;color:var(--gold-lt);font-size:.92rem;}
.stat-row{display:flex;align-items:center;gap:10px;margin:5px 0;}
.stat-label{font-size:.68rem;letter-spacing:.08em;color:#8a7060;min-width:74px;}
.bar-wrap{flex:1;height:11px;background:rgba(255,255,255,.07);border-radius:6px;overflow:hidden;
  box-shadow:inset 0 2px 4px rgba(0,0,0,.6);}
.bar-fill-hp{height:100%;border-radius:6px;
  background:linear-gradient(90deg,#7b0000,#c0392b 60%,#ff6b6b);
  box-shadow:0 0 8px rgba(192,57,43,.7);transition:width .35s ease;}
.bar-fill-mp{height:100%;border-radius:6px;
  background:linear-gradient(90deg,#003070,#2980b9 60%,#5dade2);
  box-shadow:0 0 8px rgba(41,128,185,.7);transition:width .35s ease;}
.bar-fill-od{height:100%;border-radius:6px;
  background:linear-gradient(90deg,#6a1b9a,#b366ff 60%,#ffd740);
  box-shadow:0 0 10px rgba(179,102,255,.8);transition:width .35s ease;}
.stat-val{font-size:.72rem;color:var(--text);min-width:62px;text-align:right;}
.equip-row{margin-top:10px;padding-top:8px;border-top:1px solid rgba(201,168,76,.15);
  display:flex;flex-wrap:wrap;gap:12px;font-size:.7rem;color:#8a7060;}
.equip-val{color:var(--text);font-weight:600;}
.relic-strip{margin-top:8px;display:flex;flex-wrap:wrap;gap:6px;}
.relic-pill{font-size:.62rem;padding:2px 8px;border-radius:10px;
  background:rgba(179,102,255,.15);border:1px solid rgba(179,102,255,.45);color:#e0b8ff;}
.fury-badge{display:inline-block;background:linear-gradient(135deg,#8b0000,#c0392b);
  color:#fff;font-size:.6rem;font-weight:700;letter-spacing:.1em;
  padding:2px 8px;border-radius:10px;animation:pulse-red 1s ease-in-out infinite;}
.buff-badge{display:inline-block;background:rgba(0,229,255,.16);border:1px solid rgba(0,229,255,.5);
  color:#7ef4ff;font-size:.6rem;font-weight:700;padding:2px 7px;border-radius:10px;margin-left:4px;}
@keyframes pulse-red{0%,100%{box-shadow:0 0 8px rgba(192,57,43,.8);}50%{box-shadow:0 0 18px rgba(255,80,80,1);}}

/* ── TACTICAL ENEMY BAR ── */
.enemy-stats-bar{background:rgba(20,8,12,.85);border:1px solid rgba(192,57,43,.3);
  border-radius:10px;padding:10px 14px;margin-bottom:12px;font-size:.72rem;color:#c89898;}
.enemy-top-line{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-bottom:6px;}
.enemy-intent-box{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;
  padding-top:6px;border-top:1px solid rgba(255,255,255,.07);font-size:.68rem;}
.intent-danger{color:#ff5252;font-weight:700;text-shadow:0 0 8px rgba(255,82,82,.5);}
.intent-normal{color:#f0d080;font-weight:600;}
.intent-status{color:#ff8a65;font-weight:700;}
.intent-def{color:#5dade2;font-weight:700;}
.status-chip{display:inline-block;font-size:.62rem;padding:2px 7px;border-radius:8px;margin-right:4px;font-weight:700;}
.st-bleed{background:rgba(192,57,43,.28);border:1px solid #e74c3c;color:#ff8a80;}
.st-burn{background:rgba(230,126,34,.28);border:1px solid #f39c12;color:#ffd180;}
.st-poison{background:rgba(39,174,96,.28);border:1px solid #2ecc71;color:#b9f6ca;}
.st-vuln{background:rgba(155,89,182,.35);border:1px solid #d580ff;color:#f3d1ff;}
.st-stun{background:rgba(241,196,15,.28);border:1px solid #f1c40f;color:#fff59d;}
.boss-tag{background:linear-gradient(135deg,#8b0000,#ff3d00);color:#fff;font-size:.6rem;
  font-weight:700;padding:2px 8px;border-radius:8px;letter-spacing:.1em;}

/* ── EVENT & RELIC CARDS ── */
.event-card{background:linear-gradient(135deg,rgba(35,14,28,.96),rgba(15,8,18,.96));
  border:1px solid rgba(179,102,255,.45);border-radius:12px;padding:18px;margin-bottom:14px;
  box-shadow:0 0 24px rgba(130,40,200,.2);}
.event-title{font-family:'Cinzel Decorative',serif;font-size:.95rem;color:#e0b8ff;margin-bottom:6px;}
.event-desc{font-size:.76rem;color:#c9b4cc;line-height:1.6;}
.relic-card{background:linear-gradient(135deg,rgba(40,18,45,.95),rgba(18,10,24,.95));
  border:1px solid rgba(201,168,76,.4);border-radius:10px;padding:14px;margin-bottom:8px;min-height:115px;}
.relic-name{font-family:'Cinzel Decorative',serif;font-size:.78rem;color:var(--gold-lt);margin-bottom:6px;}
.relic-desc{font-size:.68rem;color:#b8a4b8;line-height:1.5;}

/* ── CLASS CARDS / LORE / INV / MKT / LOG / GAMEOVER ── */
.class-card{background:linear-gradient(135deg,rgba(40,20,20,.9),rgba(20,10,15,.9));
  border:1px solid rgba(201,168,76,.2);border-radius:12px;padding:16px;margin-bottom:10px;
  box-shadow:4px 4px 16px rgba(0,0,0,.7);}
.class-icon{font-size:1.9rem;margin-bottom:6px;display:block;}
.class-name{font-family:'Cinzel Decorative',serif;font-size:.82rem;color:var(--gold-lt);font-weight:700;margin-bottom:6px;}
.class-desc{font-size:.66rem;color:#9a8070;line-height:1.5;margin-bottom:10px;}
.cs-stat-row{display:flex;align-items:center;gap:8px;margin-bottom:5px;}
.cs-stat-label{font-size:.62rem;color:#7a6050;min-width:66px;}
.cs-stat-bar-bg{flex:1;height:5px;background:rgba(255,255,255,.08);border-radius:3px;overflow:hidden;}
.cs-stat-bar-fill{height:100%;border-radius:3px;background:linear-gradient(90deg,#c9a84c,#f0d080);}

.lore-card{background:linear-gradient(135deg,rgba(20,12,8,.95),rgba(12,8,10,.95));
  border:1px solid rgba(201,168,76,.15);border-radius:10px;padding:18px 20px;margin:14px 0;
  font-size:.76rem;color:#8a7060;line-height:1.7;font-style:italic;}
.lore-title{font-family:'Cinzel Decorative',serif;font-size:.82rem;color:var(--gold);
  font-style:normal;letter-spacing:.1em;margin-bottom:8px;display:block;}

.inv-item,.mkt-item{background:rgba(28,16,20,.88);border:1px solid rgba(201,168,76,.18);
  border-radius:8px;padding:10px 14px;margin-bottom:8px;}
.inv-item{display:flex;align-items:center;gap:10px;}
.inv-item.rare,.mkt-item.rare{border-color:rgba(0,229,255,.4);box-shadow:0 0 12px rgba(0,229,255,.12);}
.inv-name,.mkt-name{font-size:.78rem;color:var(--text-lt);font-weight:600;}
.inv-attr,.mkt-sub{font-size:.68rem;color:#8a7060;}
.inv-val{font-size:.7rem;color:var(--gold);}
.price-tag{display:inline-block;background:linear-gradient(135deg,#3a2a08,#1a1203);
  border:1px solid rgba(201,168,76,.3);border-radius:12px;padding:2px 10px;font-size:.72rem;color:var(--gold-lt);}

.log-wrap{background:rgba(10,6,8,.92);border:1px solid rgba(201,168,76,.12);
  border-radius:8px;padding:10px 14px;margin-top:14px;max-height:140px;overflow-y:auto;}
.log-line{font-size:.71rem;color:#7a6858;line-height:1.7;border-bottom:1px solid rgba(255,255,255,.04);padding-bottom:2px;}
.log-line:first-child{color:var(--text-lt);}
.log-line.crit{color:#ff6b6b;} .log-line.loot{color:var(--gold-lt);}
.log-line.level{color:var(--green);} .log-line.magic{color:#5dade2;} .log-line.ult{color:#e0b8ff;font-weight:700;}

.gameover-wrap{text-align:center;padding:30px 20px;}
.gameover-title{font-family:'UnifrakturMaguntia',cursive;font-size:3.8rem;color:#c0392b;
  text-shadow:0 0 30px rgba(192,57,43,.8);}
.gameover-stats{background:rgba(20,10,12,.9);border:1px solid rgba(192,57,43,.3);
  border-radius:10px;padding:18px;margin:18px auto;max-width:340px;font-size:.8rem;line-height:1.9;}
.section-hdr{font-family:'Cinzel Decorative',serif;font-size:.72rem;letter-spacing:.18em;
  text-transform:uppercase;color:#7a6048;margin:6px 0 10px;
  border-bottom:1px solid rgba(201,168,76,.12);padding-bottom:5px;}
.skill-hint{font-size:.64rem;color:#8a7868;text-align:center;margin-top:4px;}
</style>
""", unsafe_allow_html=True)


# ============================================================
# CONSTANTES DE CLASSES, INIMIGOS, BOSSES, RELÍQUIAS E EVENTOS
# ============================================================
CLASSES = {
    "Guerreiro": {
        "icon": "🛡️", "hp": 190, "mana": 45, "atk": 14, "def_val": 9,
        "weapon": {"name": "Espada Curta",  "atk": 14, "type": "weapon", "rarity": "comum", "value": 30},
        "armor":  {"name": "Cota de Ferro", "def": 9,  "type": "armor",  "rarity": "comum", "value": 25},
        "desc": "Passiva: 20% bloqueio. Técnica: Golpe Escudado (quebra 2 de Postura). Ultimate: Bastião Absoluto.",
        "skill_name": "Golpe Escudado", "skill_cost": 15,
        "skill_desc": "Dano + quebra 2 de Postura + reduz 30% do dano neste turno.",
        "ult_name": "Bastião Absoluto",
        "ult_desc": "Golpe pesado + cura 30% HP + anula e contra-ataca o próximo golpe.",
        "stats": {"força": 4, "agilidade": 2, "magia": 2},
    },
    "Mago": {
        "icon": "🔮", "hp": 100, "mana": 140, "atk": 10, "def_val": 3,
        "weapon": {"name": "Cajado Aprendiz", "atk": 10, "type": "weapon", "rarity": "comum", "value": 30},
        "armor":  {"name": "Manto de Linho",  "def": 3,  "type": "armor",  "rarity": "comum", "value": 20},
        "desc": "Passiva: Itens RAROS +70% poder mágico. Técnica: Chama Arcana (Queimadura). Ultimate: Domínio do Vazio.",
        "skill_name": "Chama Arcana", "skill_cost": 15,
        "skill_desc": "Alto dano mágico + Queimadura (2 turnos, -20% ATK inimigo).",
        "ult_name": "Domínio do Vazio",
        "ult_desc": "Explosão arcana massiva + Queimadura + próxima Técnica grátis.",
        "stats": {"força": 1, "agilidade": 2, "magia": 5},
    },
    "Berserker": {
        "icon": "🪓", "hp": 230, "mana": 35, "atk": 13, "def_val": 4,
        "weapon": {"name": "Machado Gasto",  "atk": 13, "type": "weapon", "rarity": "comum", "value": 30},
        "armor":  {"name": "Pelagem Grossa", "def": 4,  "type": "armor",  "rarity": "comum", "value": 20},
        "desc": "Passiva: <25% HP ativa Fúria (+85% dano). Técnica: Corte Sangrento (Sangramento). Ultimate: Fúria Carmesim.",
        "skill_name": "Corte Sangrento", "skill_cost": 10,
        "skill_desc": "Sacrifica 6% HP por golpe brutal + Sangramento (3t) + 35% Despertar.",
        "ult_name": "Fúria Carmesim",
        "ult_desc": "Dano colossal escalado pelo HP perdido + roubo de vida de 35%.",
        "stats": {"força": 5, "agilidade": 3, "magia": 1},
    },
    "Assassino": {
        "icon": "🗡️", "hp": 125, "mana": 65, "atk": 18, "def_val": 2,
        "weapon": {"name": "Adagas Duplas", "atk": 18, "type": "weapon", "rarity": "comum", "value": 30},
        "armor":  {"name": "Couro Negro",   "def": 2,  "type": "armor",  "rarity": "comum", "value": 20},
        "desc": "Passiva: 28% esquiva + 20% stun. Técnica: Lâmina Sombria (Veneno + Crítico em status). Ultimate: Mil Sombras.",
        "skill_name": "Lâmina Sombria", "skill_cost": 15,
        "skill_desc": "Aplica Veneno (3t). Crítico garantido se inimigo tiver status negativo.",
        "ult_name": "Corte das Mil Sombras",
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
    {"id": "lamina_sedenta",  "icon": "🩸", "name": "Lâmina Sedenta",
     "desc": "+30% de dano em ataques, mas perde 4% do HP máximo ao atacar."},
    {"id": "eco_arcano",      "icon": "🔮", "name": "Eco Arcano",
     "desc": "30% de chance de sua Técnica de Classe disparar uma segunda vez."},
    {"id": "instinto_sombrio","icon": "💨", "name": "Instinto Sombrio",
     "desc": "+12% de esquiva. Esquivar ou dar Parry garante Crítico no próximo golpe."},
    {"id": "coracao_ferro",   "icon": "🛡️", "name": "Coração de Ferro",
     "desc": "+35 HP Máximo imediato e +6 DEF permanente."},
    {"id": "presa_vampiro",   "icon": "🦇", "name": "Presa do Vampiro",
     "desc": "Recupera 15% do HP máximo sempre que derrota um inimigo."},
    {"id": "foco_ki",         "icon": "⚡", "name": "Núcleo de Despertar",
     "desc": "Ganha +50% mais barra de Despertar (Overdrive) em todas as ações."},
    {"id": "lamina_toxica",   "icon": "☠️", "name": "Lâmina Tóxica",
     "desc": "Ataques básicos têm 35% de chance de aplicar Sangramento ou Veneno."},
    {"id": "quebrador",       "icon": "💥", "name": "Quebrador de Guarda",
     "desc": "+1 dano de Postura em Técnicas e +25% de dano contra alvos Vulneráveis."},
    {"id": "olho_carmesim",   "icon": "👁️", "name": "Olho Carmesim",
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
    1: "O portão rangeu ao fechar atrás de você. O cheiro de podridão e pedra úmida preencheu seus pulmões.",
    2: "As tochas piscam. Nas paredes, marcas de garras — muitas. Alguém tentou escapar.",
    3: "Uma inscrição na pedra: 'Os que chegaram até aqui já não eram humanos por inteiro.'",
    4: "O calor aumenta. O chão vibra. Algo antigo desperta nas profundezas.",
    5: "Você chegou ao topo. O trono vazio pulsa com energia escura. O castelo aguarda seu novo rei.",
}

RARITY_COLORS = {
    "comum": "#d4b896", "incomum": "#00e676", "raro": "#00e5ff", "lendário": "#ff9100",
}

ANIM_NONE        = ""
ANIM_HERO_ATTACK = "anim-hero-attack"
ANIM_HERO_MAGIC  = "anim-hero-magic"
ANIM_HERO_HIT    = "anim-hero-hit"
ANIM_HERO_DODGE  = "anim-hero-dodge"
ANIM_HERO_BLOCK  = "anim-hero-block"
ANIM_HERO_FURY   = "anim-hero-fury"
ANIM_HERO_DEATH  = "anim-hero-death"
ANIM_ENEMY_HIT   = "anim-enemy-hit"
ANIM_ENEMY_STUN  = "anim-enemy-stun"
ANIM_ENEMY_DEATH = "anim-enemy-death"


# ============================================================
# HELPERS DE ENGINE
# ============================================================
def log(msg: str, kind: str = ""):
    ts = time.strftime('%H:%M')
    st.session_state.log.insert(0, {"t": ts, "msg": msg, "kind": kind})
    if len(st.session_state.log) > 35:
        st.session_state.log.pop()

def reset_state():
    st.session_state.clear()

def has_relic(relic_id: str) -> bool:
    return any(r["id"] == relic_id for r in st.session_state.get("relics", []))

def add_overdrive(amount: int):
    ss = st.session_state
    mult = 1.5 if has_relic("foco_ki") else 1.0
    ss.overdrive = min(100, ss.overdrive + int(amount * mult))

def total_atk() -> int:
    ss = st.session_state
    return ss.weapon["atk"] + ss.bonus_atk

def total_def() -> int:
    ss = st.session_state
    return ss.armor["def"] + ss.bonus_def

def roll_enemy_intent(enemy: dict) -> dict:
    """Define a intenção do inimigo para o próximo turno (telegraphing)."""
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
    return RARITY_COLORS.get(r, "#d4b896")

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
        'game_active': False, 'hero_class': None,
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
        'arena_dmg_kind': '', 'arena_banner': '', 'dying_enemy': None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

def start_game(role: str):
    c = CLASSES[role]
    st.session_state.update({
        'game_active': True, 'hero_class': role,
        'hp': c['hp'], 'max_hp': c['hp'],
        'mana': c['mana'], 'max_mana': c['mana'],
        'gold': 120, 'overdrive': 0, 'bonus_atk': 0, 'bonus_def': 0,
        'relics': [], 'pending_relic_choices': [], 'active_event': None,
        'hero_status': {'bleed': 0, 'guard_counter': False, 'free_skill': False, 'next_crit': False},
        'weapon': dict(c['weapon']), 'armor': dict(c['armor']),
        'state': 'playing', 'floor': 1, 'kills': 0, 'kills_needed': 3,
        'inventory': [], 'market_stock': [], 'total_kills': 0, 'gold_earned': 120,
        'enemy': None, 'arena_anim': ANIM_NONE, 'arena_dmg_hero': None,
        'arena_dmg_enemy': None, 'arena_dmg_kind': '', 'arena_banner': '', 'dying_enemy': None,
        'log': [{"t": time.strftime('%H:%M'), "msg": f"⚔️ {role} entra no castelo maldito...", "kind": "level"}],
    })
    st.rerun()


# ============================================================
# MOTOR DE COMBATE TÁTICO (V2.0)
# ============================================================
def _apply_posture_damage(en: dict, amount: int) -> bool:
    """Reduz postura inimiga. Retorna True se quebrou a postura (Stagger)."""
    if amount <= 0 or en.get("stunned"):
        return False
    en["posture"] = max(0, en["posture"] - amount)
    if en["posture"] == 0:
        en["stunned"] = True
        en["status"]["vulnerable"] = 2
        log(f"💥 QUEBRA DE POSTURA! {en['name']} está ATORDOADO e VULNERÁVEL (+40% dano)!", "ult")
        return True
    return False

def _check_boss_phase2(en: dict):
    if en.get("is_boss") and not en.get("phase2") and 0 < en["hp"] <= en["max_hp"] * 0.5:
        en["phase2"] = True
        en["atk"] = int(en["atk"] * 1.25)
        en["posture"] = en["max_posture"]
        en["status"]["bleed"] = max(0, en["status"]["bleed"] - 1)
        st.session_state.arena_banner = "⚠️ FASE 2: DESPERTAR DO CHEFE!"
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
            log("👑 Você conquistou o Trono do Rei Eterno!", "ult")
        else:
            log(f"🌟 ANDAR {ss.floor} desbloqueado! Escolha sua Relíquia.", "level")
            offer_relic_choices()

def _calc_hero_damage(base_dmg: float, en: dict, force_crit: bool = False) -> tuple[int, bool]:
    ss = st.session_state
    dmg = base_dmg

    # Fúria do Berserker (<25% HP)
    if ss.hero_class == "Berserker" and (ss.hp / ss.max_hp) < 0.25:
        dmg *= 1.85
        log("🔥 FÚRIA BERSERKER ativa (+85% dano)!", "crit")

    # Relíquia Lâmina Sedenta
    if has_relic("lamina_sedenta"):
        dmg *= 1.30

    # Vulnerável (Quebra de Postura)
    if en["status"]["vulnerable"] > 0:
        vuln_mult = 1.65 if has_relic("quebrador") else 1.40
        dmg *= vuln_mult

    # Escudo do Inimigo
    if en["status"]["shield"] > 0:
        dmg *= 0.65

    # Crítico
    crit_chance = 0.10 + (0.20 if has_relic("olho_carmesim") else 0.0)
    is_crit = force_crit or ss.hero_status.get("next_crit", False) or (random.random() < crit_chance)
    if ss.hero_status.get("next_crit"):
        ss.hero_status["next_crit"] = False
    if is_crit:
        dmg *= 1.6
        log("💥 ACERTO CRÍTICO!", "crit")

    return max(1, int(dmg)), is_crit

def execute_turn(action: str):
    """action: 'attack' | 'skill' | 'defend' | 'ultimate'"""
    ss = st.session_state
    en = ss.enemy
    if not en:
        return

    c = CLASSES[ss.hero_class]
    base_atk = total_atk()
    is_rare = ss.weapon.get('rarity') in ('raro', 'lendário')

    dealt_dmg = 0
    dmg_kind = "dmg-enemy"
    hero_anim = ANIM_HERO_ATTACK
    defending = False
    turn_dmg_reduction = 0.0
    ss.arena_banner = ""

    # ── 1. AÇÃO DO JOGADOR ──
    if action == "attack":
        raw = base_atk + random.randint(4, 13)
        dealt_dmg, is_crit = _calc_hero_damage(raw, en)
        en["hp"] -= dealt_dmg
        add_overdrive(22)
        ss.mana = min(ss.max_mana, ss.mana + 10)
        if has_relic("lamina_sedenta"):
            cost_hp = max(1, int(ss.max_hp * 0.04))
            ss.hp = max(1, ss.hp - cost_hp)

        log(f"⚔️ Ataque causou {dealt_dmg} de dano em {en['name']}.", "crit" if is_crit else "")
        _apply_posture_damage(en, 1)

        if has_relic("lamina_toxica") and random.random() < 0.35:
            st_pick = random.choice(["bleed", "poison"])
            en["status"][st_pick] += 2
            log(f"☠️ Lâmina Tóxica aplicou {'Sangramento' if st_pick == 'bleed' else 'Veneno'}!", "magic")

        if ss.hero_class == "Assassino" and random.random() < 0.20 and not en["stunned"]:
            en["stunned"] = True
            log("⚡ Golpe preciso atordoou o inimigo!", "crit")
            hero_anim = ANIM_ENEMY_STUN

    elif action == "skill":
        cost = 0 if ss.hero_status.get("free_skill") else c["skill_cost"]
        if ss.mana < cost:
            st.warning(f"Mana insuficiente! Precisa de {cost} Mana.")
            return
        ss.mana -= cost
        if ss.hero_status.get("free_skill"):
            ss.hero_status["free_skill"] = False
            log("🌌 Domínio do Vazio: Técnica conjurada sem custo de mana!", "magic")

        casts = 2 if (has_relic("eco_arcano") and random.random() < 0.30) else 1
        if casts == 2:
            log("🔮 ECO ARCANO! Técnica ativada DUAS vezes!", "ult")

        posture_bonus = 1 if has_relic("quebrador") else 0

        for _ in range(casts):
            if en["hp"] <= 0:
                break
            if ss.hero_class == "Guerreiro":
                raw = base_atk * 1.15 + random.randint(6, 14)
                d, _ = _calc_hero_damage(raw, en)
                en["hp"] -= d; dealt_dmg += d
                turn_dmg_reduction = 0.30
                _apply_posture_damage(en, 2 + posture_bonus)
                hero_anim = ANIM_HERO_BLOCK
                log(f"🛡️ Golpe Escudado causou {d} de dano e abalou a guarda!", "magic")

            elif ss.hero_class == "Mago":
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
        hero_anim = ANIM_HERO_BLOCK
        log("🛡️ Postura Defensiva! (-60% dano, +15 Mana, pronto para Parry)", "magic")

    elif action == "ultimate":
        if ss.overdrive < 100:
            st.warning("Barra de Despertar ainda não atingiu 100%!")
            return
        ss.overdrive = 0
        ss.arena_banner = f"⚡ DESPERTAR: {c['ult_name'].upper()}!"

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
                en["hp"] -= d
                total_u += d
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
        en["hp"] -= b_dmg; dot_total += b_dmg
        en["status"]["bleed"] -= 1
        log(f"🩸 Sangramento causou {b_dmg} de dano em {en['name']}.", "crit")
    if en["status"]["burn"] > 0:
        f_dmg = max(6, int(base_atk * 0.35))
        en["hp"] -= f_dmg; dot_total += f_dmg
        en["status"]["burn"] -= 1
        log(f"🔥 Queimadura causou {f_dmg} de dano (ATK inimigo reduzido).", "magic")
    if en["status"]["poison"] > 0:
        p_dmg = 6 + en["status"]["poison"] * 4
        en["hp"] -= p_dmg; dot_total += p_dmg
        en["status"]["poison"] -= 1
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

        # Parry perfeito contra Golpe Carregado
        if defending and intent["type"] == "heavy":
            counter = int(base_atk * 1.15)
            en["hp"] -= counter
            dealt_dmg += counter
            add_overdrive(25)
            ss.arena_banner = "⚡ PARRY PERFEITO!"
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
                    log("🛡️ Bloqueio passivo do Guerreiro!", "")
                    final_anim = ANIM_HERO_BLOCK
                elif not defending:
                    final_anim = ANIM_HERO_HIT

                mitigated = max(2, int((raw_e - total_def() - block_bonus) * (1.0 - turn_dmg_reduction)))
                ss.hp -= mitigated
                enemy_dmg_taken_by_hero = mitigated
                add_overdrive(12)
                log(f"👹 {en['name']} usou {intent['label'].split(' ')[1]} e causou {mitigated} de dano!", "crit")

                if intent["type"] == "bleed" and not defending:
                    ss.hero_status["bleed"] = 2
                    log("🩸 Você está sangrando (2 turnos)!", "crit")

    # ── 5. SANGRAMENTO DO HERÓI & PRÓXIMA INTENÇÃO ──
    if ss.hero_status["bleed"] > 0 and ss.hp > 0:
        hb = max(3, int(ss.max_hp * 0.04))
        ss.hp -= hb
        ss.hero_status["bleed"] -= 1
        log(f"🩸 Sangramento tirou {hb} HP de você.", "crit")

    if en["status"]["vulnerable"] > 0:
        en["status"]["vulnerable"] -= 1
    if en["status"]["shield"] > 0:
        en["status"]["shield"] -= 1
    en["intent"] = roll_enemy_intent(en)

    ss.arena_anim      = final_anim
    ss.arena_dmg_enemy = (dealt_dmg + dot_total) if (dealt_dmg + dot_total) > 0 else None
    ss.arena_dmg_hero  = enemy_dmg_taken_by_hero
    ss.arena_dmg_kind  = dmg_kind

    if ss.hp <= 0:
        ss.hp = 0
        ss.arena_anim = ANIM_HERO_DEATH
        ss.state = 'player_dead'

    st.rerun()


# ============================================================
# SPRITES PIXEL-ART EM CSS BOX-SHADOW (MANTIDOS DA V1)
# ============================================================
def _px_to_shadow(pixels, scale=3):
    return ", ".join(f"{c*scale}px {r*scale}px 0 {col}" for c, r, col in pixels)

WARRIOR_PX = [
    (6,1,"#a0a0c0"),(7,1,"#c0c0e0"),(8,1,"#c0c0e0"),(9,1,"#a0a0c0"),
    (5,2,"#8080a0"),(6,2,"#c0c0e0"),(7,2,"#e0e0ff"),(8,2,"#e0e0ff"),(9,2,"#c0c0e0"),(10,2,"#8080a0"),
    (5,3,"#8080a0"),(6,3,"#c9a84c"),(7,3,"#f0d080"),(8,3,"#f0d080"),(9,3,"#c9a84c"),(10,3,"#8080a0"),
    (6,4,"#a0a0c0"),(7,4,"#d4b896"),(8,4,"#d4b896"),(9,4,"#a0a0c0"),
    (5,5,"#6060a0"),(6,5,"#8080c0"),(7,5,"#a0a0e0"),(8,5,"#a0a0e0"),(9,5,"#8080c0"),(10,5,"#6060a0"),
    (4,6,"#404080"),(5,6,"#6060a0"),(6,6,"#c9a84c"),(7,6,"#8080c0"),(8,6,"#8080c0"),(9,6,"#c9a84c"),(10,6,"#6060a0"),(11,6,"#404080"),
    (4,7,"#404080"),(5,7,"#6060a0"),(6,7,"#8080c0"),(7,7,"#a0a0e0"),(8,7,"#a0a0e0"),(9,7,"#8080c0"),(10,7,"#6060a0"),(11,7,"#404080"),
    (5,8,"#303070"),(6,8,"#6060a0"),(7,8,"#8080c0"),(8,8,"#8080c0"),(9,8,"#6060a0"),(10,8,"#303070"),
    (11,3,"#e0e0e0"),(12,2,"#f0f0f0"),(13,1,"#ffffff"),(11,4,"#c0c0c0"),(10,4,"#c9a84c"),(11,5,"#c9a84c"),
    (5,9,"#303070"),(6,9,"#505090"),(7,9,"#303070"),(8,9,"#303070"),(9,9,"#505090"),(10,9,"#303070"),
    (5,10,"#202060"),(6,10,"#404080"),(7,10,"#202060"),(8,10,"#202060"),(9,10,"#404080"),(10,10,"#202060"),
    (5,11,"#181850"),(6,11,"#303070"),(9,11,"#303070"),(10,11,"#181850"),
    (5,12,"#101040"),(6,12,"#202060"),(9,12,"#202060"),(10,12,"#101040"),
]
MAGE_PX = [
    (7,1,"#4a0080"),(8,1,"#c9a84c"),(6,2,"#6000a0"),(7,2,"#8000d0"),(8,2,"#8000d0"),(9,2,"#6000a0"),
    (5,3,"#5000a0"),(6,3,"#7000c0"),(7,3,"#9000f0"),(8,3,"#9000f0"),(9,3,"#7000c0"),(10,3,"#5000a0"),
    (6,4,"#d4b896"),(7,4,"#e8cca8"),(8,4,"#e8cca8"),(9,4,"#d4b896"),
    (6,5,"#d4b896"),(7,5,"#20a0ff"),(8,5,"#20a0ff"),(9,5,"#d4b896"),
    (6,6,"#c4a886"),(7,6,"#d4b896"),(8,6,"#d4b896"),(9,6,"#c4a886"),
    (5,7,"#3000a0"),(6,7,"#5000c0"),(7,7,"#6000e0"),(8,7,"#6000e0"),(9,7,"#5000c0"),(10,7,"#3000a0"),
    (4,8,"#2000a0"),(5,8,"#4000c0"),(6,8,"#00e5ff"),(7,8,"#5000d0"),(8,8,"#5000d0"),(9,8,"#00e5ff"),(10,8,"#4000c0"),(11,8,"#2000a0"),
    (4,9,"#2000a0"),(5,9,"#4000c0"),(6,9,"#5000d0"),(7,9,"#6000e0"),(8,9,"#6000e0"),(9,9,"#5000d0"),(10,9,"#4000c0"),(11,9,"#2000a0"),
    (5,10,"#3000a0"),(6,10,"#4000c0"),(7,10,"#5000d0"),(8,10,"#5000d0"),(9,10,"#4000c0"),(10,10,"#3000a0"),
    (12,5,"#00e5ff"),(13,4,"#80f0ff"),(12,4,"#00e5ff"),(13,3,"#ffffff"),(12,3,"#80f0ff"),
    (11,6,"#4000c0"),(12,6,"#6000e0"),(11,7,"#3000a0"),
    (6,11,"#3000a0"),(7,11,"#2000a0"),(8,11,"#2000a0"),(9,11,"#3000a0"),(6,12,"#2000a0"),(9,12,"#2000a0"),
]
BERSERK_PX = [
    (4,1,"#8b0000"),(5,1,"#a00000"),(8,1,"#a00000"),(9,1,"#8b0000"),(11,1,"#8b0000"),
    (5,2,"#c00000"),(6,2,"#8b0000"),(7,2,"#8b0000"),(8,2,"#8b0000"),(9,2,"#c00000"),(10,2,"#8b0000"),
    (5,3,"#d4b896"),(6,3,"#d4b896"),(7,3,"#e8cca8"),(8,3,"#e8cca8"),(9,3,"#d4b896"),(10,3,"#d4b896"),
    (5,4,"#d4b896"),(6,4,"#ff4040"),(7,4,"#d4b896"),(8,4,"#d4b896"),(9,4,"#ff4040"),(10,4,"#d4b896"),
    (5,5,"#c4a886"),(6,5,"#d4b896"),(7,5,"#8b0000"),(8,5,"#8b0000"),(9,5,"#d4b896"),(10,5,"#c4a886"),
    (4,6,"#6b3a2a"),(5,6,"#8b4a3a"),(6,6,"#a05a4a"),(7,6,"#b06a5a"),(8,6,"#b06a5a"),(9,6,"#a05a4a"),(10,6,"#8b4a3a"),(11,6,"#6b3a2a"),
    (3,7,"#5b2a1a"),(4,7,"#7b3a2a"),(5,7,"#ff6a00"),(6,7,"#8b4a3a"),(7,7,"#a05a4a"),(8,7,"#a05a4a"),(9,7,"#8b4a3a"),(10,7,"#ff6a00"),(11,7,"#7b3a2a"),(12,7,"#5b2a1a"),
    (3,8,"#4b1a0a"),(4,8,"#6b2a1a"),(5,8,"#8b3a2a"),(6,8,"#a04a3a"),(7,8,"#b05a4a"),(8,8,"#b05a4a"),(9,8,"#a04a3a"),(10,8,"#8b3a2a"),(11,8,"#6b2a1a"),(12,8,"#4b1a0a"),
    (13,5,"#808080"),(14,4,"#a0a0a0"),(14,5,"#c0c0c0"),(14,6,"#a0a0a0"),(13,6,"#808080"),(12,6,"#c9a84c"),(12,7,"#c9a84c"),(12,8,"#c9a84c"),
    (5,9,"#5b2a1a"),(6,9,"#6b3a2a"),(7,9,"#4b1a0a"),(8,9,"#4b1a0a"),(9,9,"#6b3a2a"),(10,9,"#5b2a1a"),
    (5,10,"#4b1a0a"),(6,10,"#5b2a1a"),(9,10,"#5b2a1a"),(10,10,"#4b1a0a"),(5,11,"#3b0a00"),(6,11,"#4b1a0a"),(9,11,"#4b1a0a"),(10,11,"#3b0a00"),
]
ASSASSIN_PX = [
    (6,1,"#1a1a2e"),(7,1,"#2a2a3e"),(8,1,"#2a2a3e"),(9,1,"#1a1a2e"),
    (5,2,"#1a1a2e"),(6,2,"#2a2a3e"),(7,2,"#3a3a4e"),(8,2,"#3a3a4e"),(9,2,"#2a2a3e"),(10,2,"#1a1a2e"),
    (5,3,"#1a1a2e"),(6,3,"#2a2a3e"),(7,3,"#d4b896"),(8,3,"#d4b896"),(9,3,"#2a2a3e"),(10,3,"#1a1a2e"),
    (5,4,"#1a1a2e"),(6,4,"#d4b896"),(7,4,"#ff3333"),(8,4,"#ff3333"),(9,4,"#d4b896"),(10,4,"#1a1a2e"),
    (5,5,"#1a1a2e"),(6,5,"#2a2a3e"),(7,5,"#d4b896"),(8,5,"#d4b896"),(9,5,"#2a2a3e"),(10,5,"#1a1a2e"),
    (5,6,"#0a0a1a"),(6,6,"#1a1a2e"),(7,6,"#2a2a3e"),(8,6,"#2a2a3e"),(9,6,"#1a1a2e"),(10,6,"#0a0a1a"),
    (4,7,"#0a0a1a"),(5,7,"#1a1a2e"),(6,7,"#c9a84c"),(7,7,"#2a2a3e"),(8,7,"#2a2a3e"),(9,7,"#c9a84c"),(10,7,"#1a1a2e"),(11,7,"#0a0a1a"),
    (4,8,"#0a0a1a"),(5,8,"#1a1a2e"),(6,8,"#2a2a3e"),(7,8,"#3a3a4e"),(8,8,"#3a3a4e"),(9,8,"#2a2a3e"),(10,8,"#1a1a2e"),(11,8,"#0a0a1a"),
    (11,5,"#c0c0c0"),(12,4,"#e0e0e0"),(13,3,"#ffffff"),(3,5,"#c0c0c0"),(2,4,"#e0e0e0"),(1,3,"#ffffff"),
    (5,9,"#0a0a1a"),(6,9,"#1a1a2e"),(7,9,"#0a0a1a"),(8,9,"#0a0a1a"),(9,9,"#1a1a2e"),(10,9,"#0a0a1a"),
    (5,10,"#0a0a1a"),(6,10,"#1a1a2e"),(9,10,"#1a1a2e"),(10,10,"#0a0a1a"),(5,11,"#050510"),(6,11,"#0a0a1a"),(9,11,"#0a0a1a"),(10,11,"#050510"),
]
SKELETON_PX = [
    (7,1,"#e8e8e8"),(8,1,"#e8e8e8"),(6,2,"#d0d0d0"),(7,2,"#f0f0f0"),(8,2,"#f0f0f0"),(9,2,"#d0d0d0"),
    (6,3,"#d0d0d0"),(7,3,"#202020"),(8,3,"#202020"),(9,3,"#d0d0d0"),(6,4,"#c0c0c0"),(7,4,"#f0f0f0"),(8,4,"#f0f0f0"),(9,4,"#c0c0c0"),
    (6,5,"#d0d0d0"),(7,5,"#b0b0b0"),(8,5,"#b0b0b0"),(9,5,"#d0d0d0"),(5,6,"#c0c0c0"),(7,6,"#e0e0e0"),(8,6,"#e0e0e0"),(10,6,"#c0c0c0"),
    (5,7,"#b0b0b0"),(6,7,"#c0c0c0"),(7,7,"#d0d0d0"),(8,7,"#d0d0d0"),(9,7,"#c0c0c0"),(10,7,"#b0b0b0"),
    (5,8,"#c0c0c0"),(7,8,"#e0e0e0"),(8,8,"#e0e0e0"),(10,8,"#c0c0c0"),(5,9,"#b0b0b0"),(6,9,"#c0c0c0"),(9,9,"#c0c0c0"),(10,9,"#b0b0b0"),
    (6,10,"#c0c0c0"),(7,10,"#a0a0a0"),(8,10,"#a0a0a0"),(9,10,"#c0c0c0"),(6,11,"#b0b0b0"),(7,11,"#909090"),(8,11,"#909090"),(9,11,"#b0b0b0"),
    (6,12,"#808080"),(9,12,"#808080"),(11,4,"#d0d0d0"),(12,3,"#e8e8e8"),(13,2,"#ffffff"),(10,5,"#a0a0a0"),(11,5,"#b0b0b0"),
]
MONSTER_PX = [
    (5,1,"#8b0000"),(4,1,"#a00000"),(10,1,"#8b0000"),(11,1,"#a00000"),
    (5,2,"#2d5a1b"),(6,2,"#3d7a2b"),(7,2,"#4d8a3b"),(8,2,"#4d8a3b"),(9,2,"#3d7a2b"),(10,2,"#2d5a1b"),
    (4,3,"#2d5a1b"),(5,3,"#3d7a2b"),(6,3,"#ff4040"),(7,3,"#4d8a3b"),(8,3,"#4d8a3b"),(9,3,"#ff4040"),(10,3,"#3d7a2b"),(11,3,"#2d5a1b"),
    (4,4,"#2d5a1b"),(5,4,"#3d7a2b"),(6,4,"#4d8a3b"),(7,4,"#ff8800"),(8,4,"#ff8800"),(9,4,"#4d8a3b"),(10,4,"#3d7a2b"),(11,4,"#2d5a1b"),
    (4,5,"#1d4a0b"),(5,5,"#2d5a1b"),(6,5,"#ffffff"),(7,5,"#3d7a2b"),(8,5,"#3d7a2b"),(9,5,"#ffffff"),(10,5,"#2d5a1b"),(11,5,"#1d4a0b"),
    (4,6,"#1d4a0b"),(5,6,"#2d5a1b"),(6,6,"#3d7a2b"),(7,6,"#4d8a3b"),(8,6,"#4d8a3b"),(9,6,"#3d7a2b"),(10,6,"#2d5a1b"),(11,6,"#1d4a0b"),
    (3,7,"#1a3a08"),(4,7,"#2d5a1b"),(5,7,"#c0392b"),(6,7,"#3d7a2b"),(7,7,"#4d8a3b"),(8,7,"#4d8a3b"),(9,7,"#3d7a2b"),(10,7,"#c0392b"),(11,7,"#2d5a1b"),(12,7,"#1a3a08"),
    (3,8,"#1a3a08"),(4,8,"#2d5a1b"),(5,8,"#3d7a2b"),(6,8,"#4d8a3b"),(7,8,"#5d9a4b"),(8,8,"#5d9a4b"),(9,8,"#4d8a3b"),(10,8,"#3d7a2b"),(11,8,"#2d5a1b"),(12,8,"#1a3a08"),
    (3,9,"#8b0000"),(2,10,"#a00000"),(3,10,"#8b0000"),(12,9,"#8b0000"),(13,10,"#a00000"),(12,10,"#8b0000"),
    (5,9,"#1d4a0b"),(6,9,"#2d5a1b"),(7,9,"#1d4a0b"),(8,9,"#1d4a0b"),(9,9,"#2d5a1b"),(10,9,"#1d4a0b"),
    (5,10,"#1a3a08"),(6,10,"#2d5a1b"),(9,10,"#2d5a1b"),(10,10,"#1a3a08"),(5,11,"#101808"),(6,11,"#1a3a08"),(9,11,"#1a3a08"),(10,11,"#101808"),
]
DRAGON_PX = [
    (1,3,"#8b0000"),(2,2,"#a00000"),(2,3,"#8b0000"),(3,2,"#c00000"),(3,3,"#a00000"),(1,4,"#700000"),(2,4,"#8b0000"),(3,4,"#8b0000"),
    (13,3,"#8b0000"),(12,2,"#a00000"),(12,3,"#8b0000"),(11,2,"#c00000"),(11,3,"#a00000"),(13,4,"#700000"),(12,4,"#8b0000"),(11,4,"#8b0000"),
    (5,2,"#c0392b"),(6,2,"#e74c3c"),(7,2,"#ff5555"),(8,2,"#ff5555"),(9,2,"#e74c3c"),(10,2,"#c0392b"),
    (5,3,"#e74c3c"),(6,3,"#ff8800"),(7,3,"#e74c3c"),(8,3,"#e74c3c"),(9,3,"#ff8800"),(10,3,"#e74c3c"),
    (4,4,"#c0392b"),(5,4,"#e74c3c"),(6,4,"#ff8800"),(7,4,"#ffcc00"),(8,4,"#ffcc00"),(9,4,"#ff8800"),(10,4,"#e74c3c"),(11,4,"#c0392b"),
    (4,5,"#ff8800"),(3,5,"#ffcc00"),(2,5,"#ff4400"),(1,5,"#ff8800"),(3,6,"#ffcc00"),(2,6,"#ff8800"),
    (5,5,"#c0392b"),(6,5,"#e74c3c"),(7,5,"#ff5555"),(8,5,"#ff5555"),(9,5,"#e74c3c"),(10,5,"#c0392b"),
    (5,6,"#a0392b"),(6,6,"#c0392b"),(7,6,"#e74c3c"),(8,6,"#e74c3c"),(9,6,"#c0392b"),(10,6,"#a0392b"),
    (5,7,"#a0392b"),(6,7,"#c0392b"),(7,7,"#ffcc00"),(8,7,"#ffcc00"),(9,7,"#c0392b"),(10,7,"#a0392b"),
    (10,8,"#8b0000"),(11,8,"#a00000"),(12,9,"#8b0000"),(13,10,"#700000"),
    (5,8,"#8b2a1a"),(6,8,"#a0392b"),(9,8,"#a0392b"),(10,8,"#8b2a1a"),(5,9,"#701a0a"),(6,9,"#8b2a1a"),(9,9,"#8b2a1a"),(10,9,"#701a0a"),
]
GHOST_PX = [
    (7,1,"#aaaaee"),(8,1,"#aaaaee"),(6,2,"#bbbbff"),(7,2,"#ccccff"),(8,2,"#ccccff"),(9,2,"#bbbbff"),
    (5,3,"#aaaaee"),(6,3,"#00e5ff"),(7,3,"#ccccff"),(8,3,"#ccccff"),(9,3,"#00e5ff"),(10,3,"#aaaaee"),
    (5,4,"#aaaaee"),(6,4,"#bbbbff"),(7,4,"#ddddff"),(8,4,"#ddddff"),(9,4,"#bbbbff"),(10,4,"#aaaaee"),
    (5,5,"#9999dd"),(6,5,"#aaaaee"),(7,5,"#bbbbff"),(8,5,"#bbbbff"),(9,5,"#aaaaee"),(10,5,"#9999dd"),
    (5,6,"#9999dd"),(6,6,"#aaaaee"),(7,6,"#bbbbff"),(8,6,"#bbbbff"),(9,6,"#aaaaee"),(10,6,"#9999dd"),
    (5,7,"#8888cc"),(6,7,"#9999dd"),(7,7,"#aaaaee"),(8,7,"#aaaaee"),(9,7,"#9999dd"),(10,7,"#8888cc"),
    (5,8,"#7777bb"),(6,8,"#8888cc"),(7,8,"#7777bb"),(8,8,"#7777bb"),(9,8,"#8888cc"),(10,8,"#7777bb"),
    (5,9,"#6666aa"),(7,9,"#5555aa"),(8,9,"#5555aa"),(10,9,"#6666aa"),(6,10,"#5555aa"),(9,10,"#5555aa"),
]

def _enemy_sprite_px(enemy_name: str):
    n = enemy_name.lower()
    if any(k in n for k in ("esqueleto","torto","osso")): return SKELETON_PX
    if any(k in n for k in ("dragão","dragao","dragon")): return DRAGON_PX
    if any(k in n for k in ("espectro","sombra","arcanista","lich","devorador","rei")): return GHOST_PX
    return MONSTER_PX

def _hero_sprite_px(hero_class: str):
    return {"Guerreiro": WARRIOR_PX, "Mago": MAGE_PX, "Berserker": BERSERK_PX, "Assassino": ASSASSIN_PX}.get(hero_class, WARRIOR_PX)


# ============================================================
# ARENA RENDERER
# ============================================================
def render_arena(enemy):
    ss        = st.session_state
    anim_cls  = ss.get('arena_anim', ANIM_NONE)
    dmg_hero  = ss.get('arena_dmg_hero')
    dmg_enemy = ss.get('arena_dmg_enemy')
    dmg_kind  = ss.get('arena_dmg_kind', '')
    banner    = ss.get('arena_banner', '')

    display_enemy = enemy or ss.get('dying_enemy')
    hero_hp_pct   = ss.hp / ss.max_hp
    enemy_hp_pct  = (max(0, display_enemy['hp']) / display_enemy['max_hp']) if display_enemy else 0

    SCALE = 3
    hero_shadow  = _px_to_shadow(_hero_sprite_px(ss.hero_class), SCALE)
    enemy_shadow = _px_to_shadow(_enemy_sprite_px(display_enemy['name'] if display_enemy else ""), SCALE) if display_enemy else ""

    enemy_name_clean = ""
    if display_enemy:
        parts = display_enemy['name'].split(' ', 1)
        enemy_name_clean = parts[1] if len(parts) > 1 else parts[0]

    dmg_html = ""
    if dmg_enemy is not None:
        color = "#00e5ff" if "magic" in dmg_kind else "#ff9944"
        dmg_html += f'<div class="dmg-num" style="right:20%;bottom:110px;color:{color}">-{dmg_enemy}</div>'
    if dmg_hero is not None:
        dmg_html += f'<div class="dmg-num" style="left:20%;bottom:110px;color:#ff4444">-{dmg_hero}</div>'

    banner_html = f'<div class="banner-pop">{banner}</div>' if banner else ""
    stun_html = '<div class="stun-pop" style="right:16%;bottom:155px">STUN!</div>' if (display_enemy and display_enemy.get('stunned')) else ""

    enemy_block = ""
    if display_enemy:
        ep = enemy_hp_pct * 100
        ehp_cur = max(0, display_enemy['hp'])
        ehp_max = display_enemy['max_hp']
        aura_cls = "boss-phase2" if display_enemy.get("phase2") else ""
        enemy_block = f"""
        <div class="hp-row">
          <span class="hp-lbl" style="color:#b87070;text-align:right">{enemy_name_clean}</span>
          <div class="hp-track"><div class="hp-fill enemy-fill" style="width:{ep:.1f}%"></div></div>
          <span class="hp-val">{ehp_cur}/{ehp_max}</span>
        </div>
        <div class="sprite-wrap enemy-wrap">
          <div class="px-sprite sprite-enemy {aura_cls}" style="box-shadow:{enemy_shadow}"></div>
          <div class="sprite-lbl" style="color:#e74c3c">{enemy_name_clean}</div>
        </div>"""

    hhp = hero_hp_pct * 100

    html = f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8">
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel+Decorative:wght@700&family=Cinzel:wght@600&display=swap');
*{{box-sizing:border-box;margin:0;padding:0;}}
body{{background:transparent;overflow:hidden;}}
.arena{{
  position:relative;
  background:linear-gradient(180deg,#0d0508 0%,#1a0a10 60%,#0a0305 100%);
  border:1px solid rgba(192,57,43,.35);border-radius:14px;
  padding:14px 16px 0;overflow:hidden;height:230px;
  box-shadow:0 0 40px rgba(0,0,0,.9),inset 0 0 60px rgba(100,0,0,.12);
  font-family:'Cinzel',serif;
}}
.arena::before{{content:'';position:absolute;bottom:60px;left:0;right:0;height:2px;
  background:linear-gradient(90deg,transparent,rgba(201,168,76,.14),rgba(201,168,76,.26),rgba(201,168,76,.14),transparent);}}
.arena::after{{content:'';position:absolute;bottom:0;left:0;right:0;height:60px;
  background:linear-gradient(0deg,rgba(10,3,8,.95),transparent);pointer-events:none;z-index:2;}}
.hp-row{{display:flex;align-items:center;gap:8px;margin-bottom:5px;z-index:5;position:relative;}}
.hp-lbl{{font-size:10px;color:#8a7060;min-width:95px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}}
.hp-track{{flex:1;height:9px;background:rgba(255,255,255,.07);border-radius:5px;overflow:hidden;}}
.hp-fill{{height:100%;border-radius:5px;transition:width .4s ease;}}
.hero-fill{{background:linear-gradient(90deg,#7b0000,#c0392b 60%,#e74c3c);}}
.enemy-fill{{background:linear-gradient(90deg,#5a0000,#8b0000 60%,#c0392b);}}
.hp-val{{font-size:9px;color:#d4b896;min-width:54px;text-align:right;}}
.vs{{position:absolute;top:48%;left:50%;transform:translate(-50%,-50%);
  font-family:'Cinzel Decorative',serif;font-size:11px;color:rgba(201,168,76,.2);letter-spacing:.18em;}}
.px-sprite{{width:{SCALE}px;height:{SCALE}px;position:relative;image-rendering:pixelated;}}
.boss-phase2{{filter:drop-shadow(0 0 10px #ff1744) contrast(1.25);}}
.sprite-wrap{{position:absolute;bottom:60px;display:flex;flex-direction:column;align-items:center;gap:6px;z-index:3;}}
.hero-wrap{{left:13%;}} .enemy-wrap{{right:13%;}}
.sprite-lbl{{font-family:'Cinzel Decorative',serif;font-size:9px;white-space:nowrap;text-shadow:0 0 8px currentColor;}}
.dmg-num{{position:absolute;font-family:'Cinzel Decorative',serif;font-weight:900;font-size:18px;
  pointer-events:none;z-index:20;animation:dmg-float 1s ease forwards;text-shadow:0 0 8px currentColor;}}
@keyframes dmg-float{{0%{{opacity:1;transform:translateY(0) scale(1.2);}}100%{{opacity:0;transform:translateY(-48px) scale(.7);}}}}
.stun-pop{{position:absolute;font-family:'Cinzel Decorative',serif;font-size:11px;color:#ffcc00;
  animation:stun-float .8s ease forwards;z-index:20;}}
@keyframes stun-float{{0%{{opacity:1;transform:translateY(0);}}100%{{opacity:0;transform:translateY(-28px);}}}}
.banner-pop{{position:absolute;top:56px;left:50%;transform:translateX(-50%);
  background:linear-gradient(90deg,transparent,rgba(150,20,220,.85),transparent);
  color:#fff;font-family:'Cinzel Decorative',serif;font-size:11px;letter-spacing:.12em;
  padding:4px 24px;white-space:nowrap;z-index:25;animation:banner-fade 1.5s ease forwards;}}
@keyframes banner-fade{{0%{{opacity:0;transform:translateX(-50%) scale(.9);}}15%,75%{{opacity:1;transform:translateX(-50%) scale(1);}}100%{{opacity:0;}}}}

.anim-hero-attack .sprite-hero{{animation:hero-slash .5s ease forwards;}}
@keyframes hero-slash{{0%{{transform:translateX(0);}}50%{{transform:translateX(55px) scaleX(1.15);}}100%{{transform:translateX(0);}}}}
.anim-hero-magic .sprite-hero{{animation:hero-cast .6s ease forwards;}}
@keyframes hero-cast{{0%,100%{{transform:translateY(0);filter:brightness(1);}}45%{{transform:translateY(-12px) scale(1.15);filter:brightness(2) hue-rotate(190deg);}}}}
.anim-hero-fury .sprite-hero{{animation:fury-aura .5s ease forwards;}}
@keyframes fury-aura{{0%,100%{{filter:brightness(1);transform:scale(1);}}40%{{filter:brightness(2.4) sepia(1) hue-rotate(-20deg);transform:scale(1.18);}}}}
.anim-hero-hit .sprite-hero{{animation:hero-hurt .45s ease forwards;}}
@keyframes hero-hurt{{0%,100%{{transform:translateX(0);}}20%{{transform:translateX(-10px);filter:brightness(2.5) sepia(1) hue-rotate(-30deg);}}50%{{transform:translateX(6px);}}}}
.anim-hero-block .sprite-hero{{animation:hero-block .45s ease forwards;}}
@keyframes hero-block{{0%,100%{{transform:translateX(0);}}35%{{transform:translateX(10px);filter:brightness(2) sepia(1) saturate(2);}}}}
.anim-hero-dodge .sprite-hero{{animation:hero-dodge .5s ease forwards;}}
@keyframes hero-dodge{{0%,100%{{transform:translate(0,0);}}40%{{transform:translate(-22px,-16px) rotate(-10deg);}}}}
.anim-hero-death .sprite-hero{{animation:hero-die 1s ease forwards;}}
@keyframes hero-die{{0%{{opacity:1;}}100%{{transform:translateY(22px) rotate(-90deg) scale(.25);opacity:0;}}}}
.anim-enemy-stun .sprite-enemy{{animation:enemy-stun .6s ease forwards;}}
@keyframes enemy-stun{{0%,100%{{transform:scaleX(-1);}}30%{{transform:scaleX(-1) rotate(12deg);}}60%{{transform:scaleX(-1) rotate(-10deg);}}}}
.anim-enemy-death .sprite-enemy{{animation:enemy-die .85s ease forwards;}}
@keyframes enemy-die{{0%{{transform:scaleX(-1);opacity:1;}}100%{{transform:scaleX(-1) scale(0) rotate(60deg);opacity:0;}}}}
.flash{{position:absolute;inset:0;pointer-events:none;z-index:10;}}
.anim-hero-attack .flash,.anim-hero-fury .flash{{animation:fl-red .5s ease forwards;}}
.anim-hero-magic .flash{{animation:fl-blue .6s ease forwards;}}
.anim-hero-hit .flash{{animation:fl-dmg .45s ease forwards;}}
.anim-enemy-death .flash{{animation:fl-gold .85s ease forwards;}}
@keyframes fl-red{{0%,100%{{background:transparent;}}40%{{background:rgba(192,57,43,.18);}}}}
@keyframes fl-blue{{0%,100%{{background:transparent;}}40%{{background:rgba(0,229,255,.18);}}}}
@keyframes fl-dmg{{0%,100%{{background:transparent;}}30%{{background:rgba(220,20,20,.22);}}}}
@keyframes fl-gold{{0%,100%{{background:transparent;}}40%{{background:rgba(201,168,76,.18);}}}}
</style></head>
<body>
<div class="arena {anim_cls}">
  <div class="hp-row">
    <span class="hp-lbl">{ss.hero_class}</span>
    <div class="hp-track"><div class="hp-fill hero-fill" style="width:{hhp:.1f}%"></div></div>
    <span class="hp-val">{ss.hp}/{ss.max_hp}</span>
  </div>
  {enemy_block}
  <div class="vs">VS</div>
  <div class="sprite-wrap hero-wrap">
    <div class="px-sprite sprite-hero" style="box-shadow:{hero_shadow}"></div>
    <div class="sprite-lbl" style="color:#c9a84c">{ss.hero_class}</div>
  </div>
  <div class="flash"></div>
  {banner_html}
  {dmg_html}
  {stun_html}
</div>
</body></html>"""

    components.html(html, height=240, scrolling=False)
    ss.arena_anim = ANIM_NONE
    ss.arena_dmg_hero = None
    ss.arena_dmg_enemy = None
    ss.arena_dmg_kind = ""
    ss.arena_banner = ""
    if not enemy:
        ss['dying_enemy'] = None


# ============================================================
# TELAS DE MENU, PAINEL DO HERÓI, EVENTOS E RELÍQUIAS
# ============================================================
def render_menu():
    st.markdown("<div class='castle-title'>Dark Castle</div>", unsafe_allow_html=True)
    st.markdown("<div class='castle-subtitle'>✦ Ascensão v2.0 ✦</div>", unsafe_allow_html=True)
    st.markdown("""
<div class="lore-card">
  <span class="lore-title">📜 A Profecia</span>
  O Castelo das Sombras ergueu-se sobre os ossos de mil guerreiros.
  Cinco andares, cinco chefes despertos. Leia a intenção dos monstros,
  quebre suas posturas e forje sua build com relíquias amaldiçoadas.
</div>""", unsafe_allow_html=True)

    st.markdown("<div class='section-hdr'>Escolha sua linhagem</div>", unsafe_allow_html=True)
    cols = st.columns(2)
    for idx, (name, data) in enumerate(CLASSES.items()):
        with cols[idx % 2]:
            st.markdown(
                f'<div class="class-card">'
                f'<span class="class-icon">{data["icon"]}</span>'
                f'<div class="class-name">{name}</div>'
                f'<div class="class-desc">{data["desc"]}</div>'
                f'{build_stat_bars(data["stats"])}</div>',
                unsafe_allow_html=True
            )
            if st.button(f"{data['icon']} Jogar como {name}", key=f"start_{name}"):
                start_game(name)

def render_hero_panel():
    ss = st.session_state
    hp_pct = ss.hp / ss.max_hp
    mp_pct = ss.mana / ss.max_mana
    od_pct = ss.overdrive / 100.0
    is_fury = ss.hero_class == "Berserker" and hp_pct < 0.25
    w_col = rarity_color(ss.weapon.get('rarity', 'comum'))
    a_col = rarity_color(ss.armor.get('rarity', 'comum'))

    badges = ""
    if is_fury:
        badges += ' <span class="fury-badge">⚡ FÚRIA</span>'
    if ss.hero_status.get("next_crit"):
        badges += '<span class="buff-badge">👁️ PRÓX. CRÍTICO</span>'
    if ss.hero_status.get("free_skill"):
        badges += '<span class="buff-badge">🌌 TÉCNICA GRÁTIS</span>'
    if ss.hero_status.get("bleed", 0) > 0:
        badges += f'<span class="status-chip st-bleed">🩸 {ss.hero_status["bleed"]}t</span>'

    relic_html = ""
    if ss.relics:
        pills = "".join(f'<span class="relic-pill" title="{r["desc"]}">{r["icon"]} {r["name"]}</span>' for r in ss.relics)
        relic_html = f'<div class="relic-strip">{pills}</div>'

    atk_extra = f" (+{ss.bonus_atk})" if ss.bonus_atk else ""
    def_extra = f" (+{ss.bonus_def})" if ss.bonus_def else ""

    st.markdown(f"""
<div class="hero-3d">
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px">
    <span class="hero-name">{CLASSES[ss.hero_class]['icon']} {ss.hero_class.upper()} {badges}</span>
    <span class="hero-gold">💰 {ss.gold}G</span>
  </div>
  <div class="stat-row"><span class="stat-label">❤️ VIDA</span>{render_bar(hp_pct,'hp')}<span class="stat-val">{ss.hp}/{ss.max_hp}</span></div>
  <div class="stat-row"><span class="stat-label">🔮 MANA</span>{render_bar(mp_pct,'mp')}<span class="stat-val">{ss.mana}/{ss.max_mana}</span></div>
  <div class="stat-row"><span class="stat-label">⚡ DESPERTAR</span>{render_bar(od_pct,'od')}<span class="stat-val">{ss.overdrive}%</span></div>
  <div class="equip-row">
    <span>⚔️ <span class="equip-val" style="color:{w_col}">{ss.weapon['name']} +{ss.weapon['atk']}{atk_extra}</span></span>
    <span>🛡️ <span class="equip-val" style="color:{a_col}">{ss.armor['name']} +{ss.armor['def']}{def_extra}</span></span>
    <span style="margin-left:auto;color:#7a6050">🏆 {ss.total_kills} abates</span>
  </div>
  {relic_html}
</div>""", unsafe_allow_html=True)

def render_relic_selector():
    ss = st.session_state
    st.markdown("""
<div class="event-card">
  <div class="event-title">✨ RELÍQUIA DO ANDAR CONQUISTADA</div>
  <div class="event-desc">Escolha 1 artefato para moldar sua build nos próximos andares:</div>
</div>""", unsafe_allow_html=True)

    cols = st.columns(len(ss.pending_relic_choices))
    for idx, relic in enumerate(ss.pending_relic_choices):
        with cols[idx]:
            st.markdown(f"""
<div class="relic-card">
  <div class="relic-name">{relic['icon']} {relic['name']}</div>
  <div class="relic-desc">{relic['desc']}</div>
</div>""", unsafe_allow_html=True)
            if st.button(f"Escolher", key=f"pick_relic_{relic['id']}"):
                ss.relics.append(relic)
                if relic["id"] == "coracao_ferro":
                    ss.max_hp += 35; ss.hp += 35; ss.bonus_def += 6
                log(f"✨ Relíquia adquirida: {relic['name']}!", "ult")
                ss.pending_relic_choices = []
                st.rerun()

def spawn_random_event() -> dict:
    events = [
        {"id": "altar", "title": "🩸 Altar de Sangue",
         "desc": "Uma estátua antiga pulsa exigindo vitalidade em troca de poder permanente."},
        {"id": "campfire", "title": "🔥 Fogueira Sombria",
         "desc": "Brasas pálidas queimam em silêncio. Um raro momento de paz dentro do castelo."},
        {"id": "smith", "title": "⚒️ Ferreiro Amaldiçoado",
         "desc": "Um espectro bate o martelo em uma bigorna de ferro negro, oferecendo temperar sua lâmina."},
    ]
    return random.choice(events)

def render_event_card():
    ss = st.session_state
    ev = ss.active_event
    st.markdown(f"""
<div class="event-card">
  <div class="event-title">{ev['title']}</div>
  <div class="event-desc">{ev['desc']}</div>
</div>""", unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    if ev["id"] == "altar":
        hp_cost = max(10, int(ss.max_hp * 0.20))
        with c1:
            if st.button(f"🩸 Sacrificar {hp_cost} HP (+7 ATK perm.)", key="ev_altar_1"):
                ss.hp = max(1, ss.hp - hp_cost)
                ss.bonus_atk += 7
                log(f"🩸 Pacto aceito: -{hp_cost} HP por +7 ATK permanente!", "ult")
                ss.active_event = None; st.rerun()
        with c2:
            if st.button("🚶 Ignorar e seguir", key="ev_altar_2"):
                log("Você deixou o altar para trás.", "")
                ss.active_event = None; st.rerun()

    elif ev["id"] == "campfire":
        with c1:
            if st.button("❤️ Descansar (+40% HP)", key="ev_camp_1"):
                heal = int(ss.max_hp * 0.40)
                ss.hp = min(ss.max_hp, ss.hp + heal)
                log(f"🔥 Descanso na fogueira: +{heal} HP.", "level")
                ss.active_event = None; st.rerun()
        with c2:
            if st.button("⚡ Meditar (100% Mana + 40% Despertar)", key="ev_camp_2"):
                ss.mana = ss.max_mana
                add_overdrive(40)
                log("⚡ Meditação concluída: Mana cheia e Despertar carregado!", "magic")
                ss.active_event = None; st.rerun()

    elif ev["id"] == "smith":
        with c1:
            if st.button("⚒️ Temperar Arma (+8 ATK por 75G)", key="ev_smith_1"):
                if ss.gold >= 75:
                    ss.gold -= 75; ss.bonus_atk += 8
                    log("⚒️ O ferreiro temperou sua lâmina (+8 ATK permanente)!", "loot")
                    ss.active_event = None; st.rerun()
                else:
                    st.warning("Ouro insuficiente (precisa de 75G)!")
        with c2:
            if st.button("🚶 Recusar", key="ev_smith_2"):
                log("Você seguiu seu caminho.", "")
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
        st.markdown(f'<div style="font-style:italic;font-size:.72rem;color:#7a6050;border-left:2px solid rgba(201,168,76,.25);padding-left:10px;margin-bottom:12px">{lore}</div>', unsafe_allow_html=True)

    prog = ss.kills / ss.kills_needed
    next_is_boss = (ss.kills == ss.kills_needed - 1) and not ss.enemy
    boss_hint = " · 🔥 CHEFE À FRENTE!" if next_is_boss else ""
    st.markdown(f"""
<div style="margin-bottom:10px">
  <div style="font-size:.66rem;color:#8a7060;letter-spacing:.08em;margin-bottom:4px">
    PROGRESSO DO ANDAR — {ss.kills}/{ss.kills_needed} abates{boss_hint}
  </div>
  <div style="height:6px;background:rgba(255,255,255,.06);border-radius:3px;overflow:hidden">
    <div style="width:{prog*100:.0f}%;height:100%;background:linear-gradient(90deg,#3a7a3a,#00ff88);border-radius:3px;transition:width .4s"></div>
  </div>
</div>""", unsafe_allow_html=True)

    if ss.enemy:
        en = ss.enemy
        render_arena(en)

        # Badges de status + postura + intenção
        pips = "🔶" * en["posture"] + "⚪" * (en["max_posture"] - en["posture"])
        chips = ""
        if en.get("stunned"):                chips += '<span class="status-chip st-stun">⭐ ATORDOADO</span>'
        if en["status"]["vulnerable"] > 0:   chips += f'<span class="status-chip st-vuln">💥 VULNERÁVEL {en["status"]["vulnerable"]}t</span>'
        if en["status"]["bleed"] > 0:        chips += f'<span class="status-chip st-bleed">🩸 SANGRAMENTO {en["status"]["bleed"]}t</span>'
        if en["status"]["burn"] > 0:         chips += f'<span class="status-chip st-burn">🔥 QUEIMADURA {en["status"]["burn"]}t</span>'
        if en["status"]["poison"] > 0:       chips += f'<span class="status-chip st-poison">☠️ VENENO {en["status"]["poison"]}t</span>'
        if en["status"]["shield"] > 0:       chips += '<span class="status-chip" style="border:1px solid #5dade2;color:#5dade2">🛡️ ESCUDO</span>'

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
            if st.button("⚔️ ATACAR (+10 Mana)", key="btn_attack"):
                execute_turn("attack")
        with b2:
            if st.button(f"✨ {c['skill_name']} ({skill_cost} Mana)", key="btn_skill"):
                execute_turn("skill")

        b3, b4 = st.columns(2)
        with b3:
            parry_hint = " [PARRY!]" if (not en.get("stunned") and intent["type"] == "heavy") else ""
            if st.button(f"🛡️ DEFENDER{parry_hint}", key="btn_defend"):
                execute_turn("defend")
        with b4:
            ult_label = f"⚡ {c['ult_name']} (PRONTA!)" if ult_ready else f"⚡ DESPERTAR ({ss.overdrive}%)"
            if st.button(ult_label, key="btn_ult", disabled=not ult_ready):
                execute_turn("ultimate")

        st.markdown(f'<div class="skill-hint">💡 <b>{c["skill_name"]}:</b> {c["skill_desc"]}</div>', unsafe_allow_html=True)

    else:
        render_arena(None)
        btn_lbl = "👑 ENFRENTAR O CHEFE DO ANDAR" if next_is_boss else "👣 EXPLORAR A SALA"
        if st.button(btn_lbl, key="btn_explore"):
            if next_is_boss:
                ss.enemy = spawn_enemy(ss.floor, is_boss=True)
                ss.arena_banner = f"👑 CHEFE DO ANDAR {ss.floor}!"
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
<div class="inv-item"><span style="font-size:1.2rem">⚔️</span>
  <div><div class="inv-name" style="color:{w_col}">{ss.weapon['name']}</div>
    <div class="inv-attr">+{ss.weapon['atk']} ATK · {ss.weapon.get('rarity','comum').upper()}</div></div></div>
<div class="inv-item"><span style="font-size:1.2rem">🛡️</span>
  <div><div class="inv-name" style="color:{a_col}">{ss.armor['name']}</div>
    <div class="inv-attr">+{ss.armor['def']} DEF · {ss.armor.get('rarity','comum').upper()}</div></div></div>""", unsafe_allow_html=True)

    if ss.relics:
        st.markdown("<div class='section-hdr' style='margin-top:12px'>Relíquias Ativas</div>", unsafe_allow_html=True)
        for r in ss.relics:
            st.markdown(f'<div class="inv-item rare"><span>{r["icon"]}</span><div><div class="inv-name">{r["name"]}</div><div class="inv-attr">{r["desc"]}</div></div></div>', unsafe_allow_html=True)

    st.markdown("<div class='section-hdr' style='margin-top:12px'>Mochila</div>", unsafe_allow_html=True)
    if not ss.inventory:
        st.markdown('<div style="color:#5a4030;font-size:.78rem;padding:8px 0">— Mochila vazia —</div>', unsafe_allow_html=True)
        return

    for i, item in enumerate(ss.inventory):
        r = item.get('rarity','comum')
        col = rarity_color(r)
        attr = f"+{item['atk']} ATK" if item['type']=='weapon' else f"+{item['def']} DEF"
        icon = "⚔️" if item['type']=='weapon' else "🛡️"
        rare_c = "rare" if r in ('raro','lendário') else ""
        st.markdown(f"""
<div class="inv-item {rare_c}"><span style="font-size:1.1rem">{icon}</span>
  <div style="flex:1"><div class="inv-name" style="color:{col}">{item['name']}</div>
    <div class="inv-attr">{attr} · {r.upper()}</div></div>
  <div class="inv-val">⚖️ {item.get('value',0)}G</div></div>""", unsafe_allow_html=True)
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
        badge = f'<span style="background:{col};color:#000;font-size:.58rem;padding:1px 6px;border-radius:8px;font-weight:700">{r.upper()}</span>' if r != "comum" else ""
        st.markdown(f"""
<div class="mkt-item {rare_c}">
  <div style="display:flex;justify-content:space-between;align-items:flex-start">
    <div class="mkt-name" style="color:{col}">{icon} {item['name']} {badge}</div>
    <div class="price-tag">💰 {item['price']}G</div>
  </div><div class="mkt-sub">{attr}</div></div>""", unsafe_allow_html=True)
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
    st.markdown(f'<div class="floor-wrapper"><span class="floor-3d">⚔️ ANDAR {ss.floor} ⚔️</span></div>', unsafe_allow_html=True)
    render_hero_panel()
    tab_c, tab_i, tab_m = st.tabs(["⚔️  COMBATE", "🎒  MOCHILA", "🛒  MERCADO"])
    with tab_c: render_combat()
    with tab_i: render_inventory()
    with tab_m: render_market()
    render_log()

def render_gameover():
    ss = st.session_state
    ss.arena_anim = ANIM_HERO_DEATH
    render_arena(None)
    st.markdown(f"""
<div class="gameover-wrap">
  <div class="gameover-title">Game Over</div>
  <div style="color:#7a4040;font-size:.82rem;margin:8px 0 18px">O castelo devorou mais uma alma.</div>
  <div class="gameover-stats">
    <div>🏰 Andar alcançado: <b style="color:var(--gold)">{ss.floor}</b></div>
    <div>⚔️ Inimigos abatidos: <b style="color:var(--gold)">{ss.total_kills}</b></div>
    <div>✨ Relíquias coletadas: <b style="color:var(--gold)">{len(ss.relics)}</b></div>
    <div>💰 Ouro acumulado: <b style="color:var(--gold)">{ss.gold_earned}G</b></div>
    <div>🧙 Classe: <b style="color:var(--gold)">{ss.hero_class}</b></div>
  </div>
</div>""", unsafe_allow_html=True)
    if st.button("🔄 RECOMEÇAR A JORNADA"):
        reset_state(); st.rerun()

def render_victory():
    ss = st.session_state
    st.markdown(f"""
<div class="gameover-wrap">
  <div style="font-family:'UnifrakturMaguntia',cursive;font-size:3.6rem;color:#c9a84c;text-shadow:0 0 30px rgba(201,168,76,.8)">Vitória!</div>
  <div style="color:#8a7040;font-size:.82rem;margin:8px 0 18px">O Rei Eterno caiu. O castelo agora responde ao seu nome.</div>
  <div class="gameover-stats">
    <div>⚔️ Inimigos abatidos: <b style="color:var(--gold)">{ss.total_kills}</b></div>
    <div>✨ Relíquias coletadas: <b style="color:var(--gold)">{len(ss.relics)}</b></div>
    <div>💰 Ouro acumulado: <b style="color:var(--gold)">{ss.gold_earned}G</b></div>
    <div>🧙 Classe: <b style="color:var(--gold)">{ss.hero_class}</b></div>
  </div>
</div>""", unsafe_allow_html=True)
    if st.button("🏆 JOGAR NOVAMENTE"):
        reset_state(); st.rerun()


# ============================================================
# ROUTER
# ============================================================
state = st.session_state.state
if   state == 'menu':        render_menu()
elif state == 'playing':     render_game()
elif state == 'player_dead': render_gameover()
elif state == 'victory':     render_victory()
