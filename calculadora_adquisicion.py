import streamlit as st

st.set_page_config(
    page_title="Calculadora de Adquisición — Psi Mammoliti",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<style>
    .metric-card {
        background: #f8f9fa;
        border-radius: 10px;
        padding: 1rem 1.25rem;
        text-align: center;
    }
    .stSlider > div > div > div { border-radius: 10px; }
    div[data-testid="metric-container"] {
        background: #f8f9fa;
        border-radius: 10px;
        padding: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# --- Datos de referencia ---
REFERENCIAS = {
    "Actual (Dic 2025 – Feb 2026)": {
        "leads": 1350, "pct_agenda": 67.0, "pct_pago": 56.7, "pct_activ": 97.5
    },
    "Año anterior (Dic 2024 – Feb 2025)": {
        "leads": 1295, "pct_agenda": 72.8, "pct_pago": 69.8, "pct_activ": 98.3
    },
    "Mejor bimestre (Ene – Feb 2025) ⭐": {
        "leads": 1340, "pct_agenda": 71.7, "pct_pago": 67.5, "pct_activ": 96.9
    },
}

OBJETIVO = 1050

# --- Header ---
st.title("📊 Calculadora de Adquisición")
st.caption("Objetivo Q1 2026: **1.050 activaciones** · Mové los sliders para simular escenarios")
st.divider()

# --- Selector de referencia ---
col_ref, _ = st.columns([2, 1])
with col_ref:
    ref_elegida = st.selectbox(
        "Cargar valores desde período de referencia",
        options=["— Personalizado —"] + list(REFERENCIAS.keys())
    )

if ref_elegida != "— Personalizado —":
    defaults = REFERENCIAS[ref_elegida]
else:
    defaults = {"leads": 1350, "pct_agenda": 67.0, "pct_pago": 56.7, "pct_activ": 97.5}

st.divider()

# --- Sliders ---
st.subheader("Parámetros del funnel")
col1, col2 = st.columns(2)

with col1:
    leads = st.slider(
        "Cantidad de leads",
        min_value=500, max_value=3000, step=10,
        value=defaults["leads"]
    )
    pct_agenda = st.slider(
        "% Lead → Agenda",
        min_value=20.0, max_value=100.0, step=0.5,
        value=defaults["pct_agenda"],
        format="%.1f%%"
    )

with col2:
    pct_pago = st.slider(
        "% Agenda → Pago",
        min_value=20.0, max_value=100.0, step=0.5,
        value=defaults["pct_pago"],
        format="%.1f%%"
    )
    pct_activ = st.slider(
        "% Pago → Activación",
        min_value=50.0, max_value=100.0, step=0.5,
        value=defaults["pct_activ"],
        format="%.1f%%"
    )

# --- Cálculos ---
agendaron = leads * pct_agenda / 100
pagaron = agendaron * pct_pago / 100
activaciones = pagaron * pct_activ / 100
pct_total = activaciones / leads * 100
progreso = min(activaciones / OBJETIVO, 1.0)

st.divider()

# --- Funnel visual ---
st.subheader("Resultado del funnel")

c1, c2, c3, c4, c5, c6, c7 = st.columns([2, 0.6, 2, 0.6, 2, 0.6, 2])

with c1:
    st.metric("Leads", f"{leads:,.0f}".replace(",", "."))
with c2:
    st.markdown(f"<div style='text-align:center; padding-top:1.2rem; color:gray; font-size:1.2rem;'>→<br><small>{pct_agenda:.1f}%</small></div>", unsafe_allow_html=True)
with c3:
    st.metric("Agendaron", f"{agendaron:,.0f}".replace(",", "."))
with c4:
    st.markdown(f"<div style='text-align:center; padding-top:1.2rem; color:gray; font-size:1.2rem;'>→<br><small>{pct_pago:.1f}%</small></div>", unsafe_allow_html=True)
with c5:
    st.metric("Pagaron", f"{pagaron:,.0f}".replace(",", "."))
with c6:
    st.markdown(f"<div style='text-align:center; padding-top:1.2rem; color:gray; font-size:1.2rem;'>→<br><small>{pct_activ:.1f}%</small></div>", unsafe_allow_html=True)
with c7:
    delta_val = int(round(activaciones)) - OBJETIVO
    delta_str = f"{delta_val:+,.0f} vs objetivo".replace(",", ".")
    st.metric(
        "Activaciones",
        f"{activaciones:,.0f}".replace(",", "."),
        delta=delta_str,
        delta_color="normal"
    )

st.divider()

# --- Barra de progreso ---
st.subheader(f"Progreso hacia el objetivo: {int(round(activaciones)):,} / {OBJETIVO:,}".replace(",", "."))

if activaciones >= OBJETIVO:
    st.success(f"✅ Objetivo alcanzado — {int(round(activaciones)):,} activaciones ({pct_total:.1f}% Lead→Activación)".replace(",", "."))
elif activaciones >= OBJETIVO * 0.8:
    st.warning(f"⚠️ Cerca del objetivo — faltan {int(round(OBJETIVO - activaciones)):,} activaciones".replace(",", "."))
else:
    st.error(f"❌ Lejos del objetivo — faltan {int(round(OBJETIVO - activaciones)):,} activaciones".replace(",", "."))

st.progress(progreso)

st.divider()

# --- Análisis de brecha ---
st.subheader("¿Qué hay que mover para llegar a 1.050?")

gap = OBJETIVO - activaciones

if activaciones < OBJETIVO:
    leads_necesarios = OBJETIVO / (pct_agenda / 100) / (pct_pago / 100) / (pct_activ / 100)
    agenda_necesario = OBJETIVO / leads / (pct_pago / 100) / (pct_activ / 100) * 100
    pago_necesario = OBJETIVO / leads / (pct_agenda / 100) / (pct_activ / 100) * 100

    col_a, col_b, col_c = st.columns(3)

    with col_a:
        delta_leads = leads_necesarios - leads
        st.metric(
            "Leads necesarios",
            f"{int(round(leads_necesarios)):,}".replace(",", "."),
            delta=f"+{int(round(delta_leads)):,} más".replace(",", "."),
            delta_color="inverse"
        )
        st.caption("Manteniendo todos los % iguales")

    with col_b:
        if agenda_necesario <= 100:
            delta_agenda = agenda_necesario - pct_agenda
            st.metric(
                "% Lead→Agenda necesario",
                f"{agenda_necesario:.1f}%",
                delta=f"{delta_agenda:+.1f}pp",
                delta_color="inverse"
            )
        else:
            st.metric("% Lead→Agenda necesario", "> 100%", delta="No alcanza solo con esta palanca")
        st.caption("Con leads y otros % iguales")

    with col_c:
        if pago_necesario <= 100:
            delta_pago = pago_necesario - pct_pago
            st.metric(
                "% Agenda→Pago necesario",
                f"{pago_necesario:.1f}%",
                delta=f"{delta_pago:+.1f}pp",
                delta_color="inverse"
            )
        else:
            st.metric("% Agenda→Pago necesario", "> 100%", delta="No alcanza solo con esta palanca")
        st.caption("Con leads y otros % iguales")
else:
    st.success("Con los parámetros actuales ya se supera el objetivo. Probá reducir algún % para ver el límite inferior.")

st.divider()

# --- Tabla comparativa ---
st.subheader("Comparativa entre períodos")

import pandas as pd

rows = []
for nombre, r in REFERENCIAS.items():
    ag = r["leads"] * r["pct_agenda"] / 100
    pa = ag * r["pct_pago"] / 100
    ac = pa * r["pct_activ"] / 100
    rows.append({
        "Período": nombre,
        "Leads": int(r["leads"]),
        "Agendaron": int(round(ag)),
        "Pagaron": int(round(pa)),
        "Activaciones": int(round(ac)),
        "% Lead→Agenda": f"{r['pct_agenda']}%",
        "% Agenda→Pago": f"{r['pct_pago']}%",
        "% Pago→Activ.": f"{r['pct_activ']}%",
        "% Lead→Activ.": f"{ac/r['leads']*100:.1f}%",
    })

rows.append({
    "Período": "🔵 Simulación actual",
    "Leads": int(leads),
    "Agendaron": int(round(agendaron)),
    "Pagaron": int(round(pagaron)),
    "Activaciones": int(round(activaciones)),
    "% Lead→Agenda": f"{pct_agenda:.1f}%",
    "% Agenda→Pago": f"{pct_pago:.1f}%",
    "% Pago→Activ.": f"{pct_activ:.1f}%",
    "% Lead→Activ.": f"{pct_total:.1f}%",
})

df = pd.DataFrame(rows)
st.dataframe(df, use_container_width=True, hide_index=True)

st.divider()
st.caption("MVP v1.0 · Próximas versiones: filtro por región, pricing por región")
