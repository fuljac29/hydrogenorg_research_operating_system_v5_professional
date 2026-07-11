import streamlit as st

st.set_page_config(
    page_title="HydrogenOrg Research Operating System V5 Professional",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

PLASMA_URL = "https://hydrogenorgplasmavsconventionalhydrogensimulatorv2-53vqgkmhhe9.streamlit.app/"
SITE_URL = "https://hydrogenorg.ch/en/"
CONTACT_URL = "https://hydrogenorg.ch/en/contact/"
JOIN_URL = "https://hydrogenorg.ch/en/join/"
PARTNERS_URL = "https://hydrogenorg.ch/en/for-partners-funders/"
DESALINATION_URL = "https://hydrogenorg.ch/en/plasma-desalination-systems/"

def has_access() -> bool:
    return bool(st.session_state.get("research_access", False))

def require_access(name: str) -> bool:
    if has_access():
        return True
    st.warning(f"{name} requires Research access.")
    st.info("Open Access Control and enter the Research password.")
    return False

st.markdown("""
<style>
:root{--bg:#05101a;--panel:#0b1b2a;--line:rgba(255,255,255,.09);--text:#eef7fb;--muted:#91a7b7;--cyan:#19c7ff;--green:#62c945;--orange:#ff8a3d}
.stApp{background:radial-gradient(circle at 84% 4%,rgba(25,199,255,.11),transparent 24%),radial-gradient(circle at 8% 26%,rgba(98,201,69,.08),transparent 21%),var(--bg);color:var(--text)}
.block-container{max-width:1580px;padding-top:1rem;padding-bottom:4rem}
[data-testid="stSidebar"]{background:#06101a;border-right:1px solid var(--line)}
[data-testid="stSidebar"] *{color:var(--text)}
h1,h2,h3,h4{color:var(--text)!important} p,li{color:var(--muted)}
.top{display:flex;justify-content:space-between;align-items:center;padding:15px 20px;border:1px solid var(--line);border-radius:14px;background:rgba(10,24,38,.9);margin-bottom:18px}
.brand{font-size:20px;font-weight:900;letter-spacing:1.3px;text-transform:uppercase}.brand span{color:var(--green)}
.badge{color:var(--green);font-size:11px;font-weight:900;text-transform:uppercase;letter-spacing:1.1px}
.hero{padding:34px;border-radius:20px;border:1px solid var(--line);background:linear-gradient(135deg,rgba(13,27,42,.99),rgba(16,42,61,.94));margin-bottom:22px}
.kicker{color:var(--green);font-size:12px;font-weight:900;text-transform:uppercase;letter-spacing:1.8px;margin-bottom:10px}
.title{margin:0 0 16px;color:var(--text);font-size:49px;line-height:1.04;font-weight:900;letter-spacing:1.7px;text-transform:uppercase}.title span{color:var(--cyan)}
.lead{max-width:1180px;color:var(--muted);font-size:18px;line-height:1.65}
.section{margin-top:24px;padding:24px;border-radius:18px;border:1px solid var(--line);background:rgba(10,24,38,.76)}
.section h2{margin:0 0 18px;font-size:26px;text-transform:uppercase}
.metrics{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.metric{padding:18px;border-radius:14px;border:1px solid var(--line);background:rgba(255,255,255,.025)}
.metric small{display:block;color:var(--muted);font-size:10px;font-weight:900;text-transform:uppercase;letter-spacing:1px}.metric strong{display:block;margin-top:10px;color:var(--text);font-size:24px}.metric em{display:block;margin-top:7px;color:var(--cyan);font-size:11px;font-style:normal}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.card{padding:22px;min-height:210px;border-radius:16px;border:1px solid var(--line);background:linear-gradient(180deg,rgba(13,27,42,.99),rgba(8,19,31,.99))}
.card.live{border-color:rgba(98,201,69,.38)}.card.review{border-color:rgba(25,199,255,.28)}.card.locked{border-color:rgba(255,138,61,.26)}
.icon{width:52px;height:52px;border-radius:50%;display:flex;align-items:center;justify-content:center;border:1px solid rgba(25,199,255,.32);color:var(--cyan);background:rgba(25,199,255,.06);font-weight:900;margin-bottom:18px}
.status{display:inline-flex;margin-top:16px;padding:7px 10px;border-radius:999px;border:1px solid var(--line);font-size:10px;font-weight:900;text-transform:uppercase}.status.live{color:var(--green)}.status.review{color:var(--cyan)}.status.locked{color:var(--orange)}
.progress{display:grid;gap:13px}.prow{display:grid;grid-template-columns:170px 1fr 52px;gap:14px;align-items:center}.track{height:10px;border-radius:999px;overflow:hidden;background:rgba(255,255,255,.06)}.fill{height:100%;background:linear-gradient(90deg,var(--cyan),var(--green))}.pval{color:var(--cyan);font-size:12px;font-weight:900}
.roadmap{display:grid;grid-template-columns:repeat(5,1fr);gap:14px}.step{padding:18px;border-radius:14px;border:1px solid var(--line);background:rgba(255,255,255,.025)}.step b{color:var(--green)}.step h4{margin:10px 0 8px;text-transform:uppercase}.step p{margin:0;font-size:13px;line-height:1.55}
.footer{margin-top:26px;padding:22px;border-radius:16px;border:1px solid var(--line);background:linear-gradient(135deg,rgba(25,199,255,.05),rgba(98,201,69,.05))}
div.stButton>button,div.stLinkButton>a{border-radius:8px!important;min-height:44px!important;font-weight:800!important}
@media(max-width:1000px){.grid{grid-template-columns:1fr 1fr}.metrics,.roadmap{grid-template-columns:1fr 1fr}}
@media(max-width:650px){.grid,.metrics,.roadmap{grid-template-columns:1fr}.title{font-size:34px}.top{flex-direction:column;align-items:flex-start}.prow{grid-template-columns:1fr}}
</style>
""", unsafe_allow_html=True)

st.sidebar.markdown("## HYDROGENORG")
st.sidebar.caption("Research Operating System V5 Professional")
workspace = st.sidebar.radio(
    "Workspace",
    [
        "Command Dashboard",
        "Digital Twin",
        "Plasma Hydrogen",
        "Geothermal Systems",
        "Plasma Desalination",
        "Marine Systems",
        "Reactor Engineering",
        "Economic Analysis",
        "AI Research Assistant",
        "Research Documents",
        "Latest Research",
        "Reports & Validation",
        "Partner Room",
        "Access Control",
    ],
)
st.sidebar.markdown("---")
if has_access():
    st.sidebar.success("Research access active")
else:
    st.sidebar.info("Public research mode")
st.sidebar.link_button("HydrogenOrg.ch", SITE_URL, width="stretch")
st.sidebar.link_button("Contact", CONTACT_URL, width="stretch")
st.sidebar.link_button("Join", JOIN_URL, width="stretch")

st.markdown(
    '<div class="top"><div class="brand">HYDROGEN<span>ORG.CH</span> · RESEARCH OPERATING SYSTEM V5 PROFESSIONAL</div><div class="badge">Digital Twin · Research · Validation · Partnerships</div></div>',
    unsafe_allow_html=True,
)

if workspace == "Command Dashboard":
    st.markdown(
        '<div class="hero"><div class="kicker">HydrogenOrg Research Operating System</div><div class="title">Research Control, Digital Twin, Validation and <span>Partner Operations.</span></div><div class="lead">A professional command environment for live simulators, protected engineering workspaces, validation progress, research documents and future pilot pathways.</div></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="metrics"><div class="metric"><small>Live simulations</small><strong>3</strong><em>Public research layer</em></div><div class="metric"><small>Research modules</small><strong>8</strong><em>Professional architecture</em></div><div class="metric"><small>Validation projects</small><strong>5</strong><em>Conceptual / expert review</em></div><div class="metric"><small>Operating system</small><strong>V5 Pro</strong><em>Digital Twin enabled</em></div></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="section"><h2>Live Research Status</h2><div class="grid"><div class="card live"><div class="icon">PH</div><h3>Plasma Hydrogen</h3><p>Comparison simulator available.</p><span class="status live">Online</span></div><div class="card live"><div class="icon">GT</div><h3>Geothermal</h3><p>Research architecture active.</p><span class="status live">Online</span></div><div class="card live"><div class="icon">H₂O</div><h3>Desalination</h3><p>Engineering layer active.</p><span class="status live">Online</span></div><div class="card review"><div class="icon">MS</div><h3>Marine Systems</h3><p>Hybrid-electric architecture under review.</p><span class="status review">Under review</span></div><div class="card locked"><div class="icon">RE</div><h3>Reactor Engineering</h3><p>Protected technical workspace.</p><span class="status locked">Research access</span></div><div class="card locked"><div class="icon">PR</div><h3>Partner Room</h3><p>Protected pilot workspace.</p><span class="status locked">Protected</span></div></div></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="section"><h2>Validation Progress</h2><div class="progress"><div class="prow"><b>Plasma Comparison</b><div class="track"><div class="fill" style="width:72%"></div></div><div class="pval">72%</div></div><div class="prow"><b>Geothermal</b><div class="track"><div class="fill" style="width:58%"></div></div><div class="pval">58%</div></div><div class="prow"><b>Desalination</b><div class="track"><div class="fill" style="width:61%"></div></div><div class="pval">61%</div></div><div class="prow"><b>Marine Systems</b><div class="track"><div class="fill" style="width:39%"></div></div><div class="pval">39%</div></div></div></div>',
        unsafe_allow_html=True,
    )
    c1, c2, c3 = st.columns(3)
    with c1:
        st.link_button("Launch Plasma Simulator", PLASMA_URL, width="stretch")
    with c2:
        st.link_button("Technical Review", CONTACT_URL, width="stretch")
    with c3:
        st.link_button("Partners & Funders", PARTNERS_URL, width="stretch")
    st.markdown(
        '<div class="section"><h2>Roadmap</h2><div class="roadmap"><div class="step"><b>2026</b><h4>Simulation</h4><p>Public models and operating system.</p></div><div class="step"><b>2027</b><h4>Validation</h4><p>Expert review and prototype scope.</p></div><div class="step"><b>2028</b><h4>Prototype</h4><p>Subsystem tests and integration.</p></div><div class="step"><b>2029</b><h4>Pilot</h4><p>Partner-backed pilot pathway.</p></div><div class="step"><b>2030</b><h4>Deployment</h4><p>Dedicated deployment vehicle.</p></div></div></div>',
        unsafe_allow_html=True,
    )

elif workspace == "Digital Twin":
    st.markdown("## HydrogenOrg Digital Twin")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        temperature = st.slider("Reactor temperature (°C)", 1500, 10000, 5000, 250)
    with c2:
        steam_flow = st.slider("Steam flow (kg/h)", 10, 500, 120, 10)
    with c3:
        plasma_power = st.slider("Plasma power (kW)", 50, 5000, 850, 50)
    with c4:
        recovery = st.slider("Thermal recovery (%)", 0, 90, 48, 1)

    hydrogen_index = max(
        0.0,
        plasma_power * (temperature / 5000.0) * (steam_flow / 120.0) / 1000.0,
    )
    recovered_power = plasma_power * recovery / 100.0

    svg = f"""
<div style="border:1px solid rgba(255,255,255,.09);border-radius:18px;padding:18px;background:#081725;overflow:hidden">
<svg viewBox="0 0 1200 520" width="100%" role="img" aria-label="HydrogenOrg conceptual digital twin">
<defs>
  <linearGradient id="rg"><stop offset="0%" stop-color="#7e55d8"/><stop offset="50%" stop-color="#19c7ff"/><stop offset="100%" stop-color="#62c945"/></linearGradient>
  <marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto"><path d="M0,0 L0,6 L9,3 z" fill="#19c7ff"/></marker>
</defs>
<rect x="30" y="60" width="200" height="130" rx="18" fill="#0d2234" stroke="#19c7ff"/>
<text x="130" y="105" text-anchor="middle" fill="#eef7fb" font-size="22" font-weight="700">STEAM FEED</text>
<text x="130" y="140" text-anchor="middle" fill="#91a7b7" font-size="17">{steam_flow} kg/h</text>
<rect x="320" y="38" width="270" height="175" rx="25" fill="#10263a" stroke="url(#rg)" stroke-width="4"/>
<circle cx="455" cy="125" r="48" fill="none" stroke="#7e55d8" stroke-width="8"><animate attributeName="r" values="38;52;38" dur="2.4s" repeatCount="indefinite"/><animate attributeName="opacity" values=".5;1;.5" dur="2.4s" repeatCount="indefinite"/></circle>
<text x="455" y="88" text-anchor="middle" fill="#eef7fb" font-size="21" font-weight="700">PLASMA REACTOR</text>
<text x="455" y="150" text-anchor="middle" fill="#19c7ff" font-size="18">{temperature:,} °C</text>
<text x="455" y="178" text-anchor="middle" fill="#62c945" font-size="16">{plasma_power} kW</text>
<rect x="690" y="60" width="205" height="130" rx="18" fill="#0d2234" stroke="#62c945"/>
<text x="792" y="105" text-anchor="middle" fill="#eef7fb" font-size="22" font-weight="700">H₂ SEPARATION</text>
<text x="792" y="140" text-anchor="middle" fill="#62c945" font-size="17">Index {hydrogen_index:.2f}</text>
<rect x="970" y="60" width="200" height="130" rx="18" fill="#0d2234" stroke="#ff8a3d"/>
<text x="1070" y="105" text-anchor="middle" fill="#eef7fb" font-size="22" font-weight="700">H₂ OUTPUT</text>
<rect x="335" y="325" width="240" height="120" rx="18" fill="#0d2234" stroke="#ff8a3d"/>
<text x="455" y="367" text-anchor="middle" fill="#eef7fb" font-size="21" font-weight="700">HEAT RECOVERY</text>
<text x="455" y="402" text-anchor="middle" fill="#ff8a3d" font-size="18">{recovered_power:.1f} kW</text>
<rect x="700" y="325" width="220" height="120" rx="18" fill="#0d2234" stroke="#19c7ff"/>
<text x="810" y="367" text-anchor="middle" fill="#eef7fb" font-size="21" font-weight="700">POWER LOOP</text>
<path d="M230 125 L320 125" stroke="#19c7ff" stroke-width="5" marker-end="url(#arrow)" stroke-dasharray="12 10"><animate attributeName="stroke-dashoffset" from="0" to="-44" dur="1.5s" repeatCount="indefinite"/></path>
<path d="M590 125 L690 125" stroke="#62c945" stroke-width="5" marker-end="url(#arrow)" stroke-dasharray="12 10"><animate attributeName="stroke-dashoffset" from="0" to="-44" dur="1.2s" repeatCount="indefinite"/></path>
<path d="M895 125 L970 125" stroke="#19c7ff" stroke-width="5" marker-end="url(#arrow)" stroke-dasharray="12 10"><animate attributeName="stroke-dashoffset" from="0" to="-44" dur="1.1s" repeatCount="indefinite"/></path>
<path d="M455 213 L455 325" stroke="#ff8a3d" stroke-width="5" marker-end="url(#arrow)" stroke-dasharray="12 10"><animate attributeName="stroke-dashoffset" from="0" to="-44" dur="1.4s" repeatCount="indefinite"/></path>
<path d="M575 385 L700 385" stroke="#19c7ff" stroke-width="5" marker-end="url(#arrow)" stroke-dasharray="12 10"><animate attributeName="stroke-dashoffset" from="0" to="-44" dur="1.3s" repeatCount="indefinite"/></path>
<text x="600" y="500" text-anchor="middle" fill="#91a7b7" font-size="15">Conceptual digital twin — not a certified process-control system</text>
</svg>
</div>
"""
    st.markdown(svg, unsafe_allow_html=True)

elif workspace == "Plasma Hydrogen":
    st.markdown("## Plasma Hydrogen")
    st.link_button("Open Plasma Simulator", PLASMA_URL, width="stretch")
    st.warning("Scenario comparison, not a certified industrial claim.")

elif workspace == "Geothermal Systems":
    st.markdown("## Geothermal Systems")
    st.info("Structured research module for heat baselines, recovery and hybrid integration.")

elif workspace == "Plasma Desalination":
    st.markdown("## Plasma Desalination")
    st.link_button("Open Plasma Desalination Project", DESALINATION_URL, width="stretch")

elif workspace == "Marine Systems":
    st.markdown("## Marine Systems")
    st.warning("Conceptual hybrid-electric marine research layer.")

elif workspace == "Reactor Engineering":
    if require_access("Reactor Engineering"):
        st.markdown("## Reactor Engineering")
        pressure = st.slider("Pressure (bar)", 1.0, 40.0, 8.0, 0.5)
        temperature = st.slider("Plasma temperature (°C)", 1000, 12000, 5000, 250)
        c1, c2 = st.columns(2)
        with c1:
            st.metric("Pressure", f"{pressure:.1f} bar")
        with c2:
            st.metric("Temperature", f"{temperature:,} °C")

elif workspace == "Economic Analysis":
    if require_access("Economic Analysis"):
        st.markdown("## Economic Analysis")
        electricity = st.number_input("Electricity cost per kWh", 0.0, 5.0, 0.12, 0.01)
        sec = st.number_input("Specific electricity consumption (kWh/kg H₂)", 20.0, 100.0, 50.0, 0.5)
        st.metric("Indicative energy cost per kg H₂", f"{electricity * sec:.2f}")

elif workspace == "AI Research Assistant":
    if require_access("AI Research Assistant"):
        st.markdown("## AI Research Assistant")
        question = st.text_area("Ask a research question")
        if st.button("Generate review framework"):
            if question.strip():
                st.markdown(
                    f"**Question:** {question}\n\n"
                    "1. Define system boundary.\n"
                    "2. Identify benchmark.\n"
                    "3. Separate evidence from assumptions.\n"
                    "4. Run sensitivity analysis.\n"
                    "5. Define validation requirements."
                )
            else:
                st.warning("Enter a question.")

elif workspace == "Research Documents":
    st.markdown("## Research Documents")
    st.markdown(
        "- Plasma vs Conventional Hydrogen — Engineering Notes\n"
        "- Geothermal Plasma Desalination — Research Brief\n"
        "- Marine Hybrid Systems — Validation Requirements"
    )

elif workspace == "Latest Research":
    st.markdown("## Latest Research")
    st.info("Prepared for future WordPress or LinkedIn feed integration.")

elif workspace == "Reports & Validation":
    st.markdown("## Reports & Validation")
    st.link_button("Contact HydrogenOrg for Technical Review", CONTACT_URL, width="stretch")

elif workspace == "Partner Room":
    if require_access("Partner Room"):
        st.markdown("## Partner Room")
        st.success("Protected partner workspace unlocked.")
        st.markdown(
            "- Validation scope\n"
            "- Technical work packages\n"
            "- Pilot sites\n"
            "- Funding pathways\n"
            "- NDA workflow"
        )

elif workspace == "Access Control":
    st.markdown("## Research Access")
    try:
        expected = str(st.secrets.get("RESEARCH_ACCESS_PASSWORD", "")).strip()
    except Exception:
        expected = ""

    if not expected:
        st.warning("Add RESEARCH_ACCESS_PASSWORD in Manage app → Settings → Secrets.")
    elif has_access():
        st.success("Research access is active.")
        if st.button("Lock research workspace"):
            st.session_state["research_access"] = False
            st.rerun()
    else:
        password = st.text_input("Research password", type="password")
        if st.button("Unlock", type="primary"):
            if password == expected:
                st.session_state["research_access"] = True
                st.rerun()
            else:
                st.error("Incorrect password.")

st.markdown(
    '<div class="footer"><strong>HydrogenOrg operating principle:</strong><br>'
    'HydrogenOrg is the open research and simulation layer. '
    'Future companies and pilot vehicles are the deployment layer.</div>',
    unsafe_allow_html=True,
)
