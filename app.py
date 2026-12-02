import streamlit as st
import requests
import json
import time
import urllib.parse

# Configuration
API_URL = "http://localhost:8000"

st.set_page_config(page_title="Bubbala Sales App", page_icon="🐺", layout="wide")

# --- MODERN UI CSS ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .stApp {
        background: linear-gradient(135deg, #1E1E2F 0%, #0F0F1E 100%);
    }
    
    /* Botones principales */
    .stButton > button {
        background: linear-gradient(135deg, #7C3AED 0%, #A855F7 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 14px 28px !important;
        font-weight: 600 !important;
        font-size: 16px !important;
        box-shadow: 0 4px 15px rgba(124, 58, 237, 0.4) !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) scale(1.02) !important;
        box-shadow: 0 8px 25px rgba(124, 58, 237, 0.6) !important;
    }
    
    .stButton > button:active {
        transform: scale(0.98) !important;
    }
    
    /* Cards y contenedores */
    .stExpander, .stTabs, div[data-testid="stExpander"] {
        background: rgba(30, 30, 47, 0.6) !important;
        border: 1px solid rgba(124, 58, 237, 0.2) !important;
        border-radius: 16px !important;
        backdrop-filter: blur(10px) !important;
    }
    
    /* Inputs */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div > select {
        background: rgba(255, 255, 255, 0.05) !important;
        border: 1px solid rgba(124, 58, 237, 0.3) !important;
        border-radius: 10px !important;
        color: white !important;
        padding: 12px !important;
        transition: all 0.2s ease !important;
    }
    
        border-left: 4px solid #7C3AED !important;
        border-radius: 12px !important;
        padding: 16px !important;
    }
</style>
""", unsafe_allow_html=True)

def check_backend():
    try:
        requests.get(f"{API_URL}/", timeout=2)
        return True, ""
    except Exception as e:
        return False, str(e)

def main():
    # Header
    st.markdown("# 🐺 Bubbala Sales")
    st.caption("Tu asistente de ventas inteligente")

    is_online, error_msg = check_backend()
    if not is_online:
        st.error(f"⚠️ El cerebro no está conectado.\n\nEjecuta `run_brain.bat` primero.\n\n{error_msg}")
        return

    # Sidebar simple
    with st.sidebar:
        st.markdown("### 🧠 Estado del Sistema")
        st.success("🟢 Online")
        st.divider()
        st.markdown("**Agentes activos:**")
        st.markdown("🕵️ Sherlock - Investigador")
        st.markdown("♟️ Kasparov - Estratega")
        st.markdown("🎨 Da Vinci - Creador")

    # Tabs principales
    tab1, tab2, tab3 = st.tabs(["🎯 Nuevo Cliente", "🚀 Batch", "📂 Mis Activos"])

    with tab1:
        st.markdown("### 👋 Datos del cliente")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            lead_name = st.text_input("🙋 Nombre", "Juan Pérez", key="name")
            lead_rubro = st.text_input("🏪 ¿A qué se dedica?", "Café", key="rubro")
            lead_phone = st.text_input("📱 Teléfono", "+54 9 11...", key="phone")
            
        with col2:
            lead_size = st.selectbox("📊 Tamaño del negocio", ["Micro (1 persona)", "PyME (2-50)", "Grande (50+)"], key="size")
            lead_platforms = st.multiselect("📲 ¿Dónde está?", ["Instagram", "Facebook", "LinkedIn", "TikTok", "Web"], default=["Instagram"], key="platforms")
            lead_metrics = st.text_input("📈 Seguidores / Ventas", "1500 seguidores", key="metrics")

        with col3:
            lead_url = st.text_input("🌐 Web o perfil", "instagram.com/...", key="url")
            product = st.selectbox("🎁 ¿Qué le ofrecés?", ["Gestión de Redes", "Publicidad (Ads)", "Branding", "Página Web"], key="product")
            history = st.text_area("📝 Notas", "Cliente referido, interesado en crecer", key="history")

        st.divider()

        if st.button("🔥 Empezar ahora", type="primary", use_container_width=True):
            with st.status("🐺 Analizando...", expanded=True) as status:
                
                # 1. Sherlock
                st.write("🕵️ **Investigando** al cliente...")
                try:
                    resp = requests.post(f"{API_URL}/analyze_lead", json={
                        "name": lead_name,
                        "rubro": lead_rubro,
                        "history": history,
                        "url": lead_url,
                        "phone": lead_phone,
                        "business_size": lead_size,
                        "active_platforms": ", ".join(lead_platforms),
                        "current_metrics": lead_metrics
                    }, timeout=30)
                    data = resp.json()
                    profile = data["profile"]
                    search = data.get("search_data", "")
                    
                    if search:
                        with st.expander("🔍 Lo que encontré en internet"):
                            st.code(search[:500], language="text")
                    
                    st.success("✅ Perfil listo")
                    with st.expander("📊 Ver perfil completo"):
                        st.json(profile)
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
                    st.stop()

                # 2. Kasparov
                st.write("♟️ **Armando** la estrategia...")
                try:
                    resp = requests.post(f"{API_URL}/generate_strategy", json={
                        "lead": {"name": lead_name, "rubro": lead_rubro},
                        "profile": profile
                    }, timeout=30)
                    strategy = resp.json()["strategy"]
                    st.success("✅ Estrategia lista")
                    with st.expander("🎯 Ver estrategia"):
                        st.json(strategy)
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
                    st.stop()

                # 3. Da Vinci
                st.write("🎨 **Creando** mensajes y propuesta...")
                try:
                    resp = requests.post(f"{API_URL}/create_content", json={
                        "lead": {"name": lead_name, "rubro": lead_rubro},
                        "strategy": strategy,
                        "product": product
                    }, timeout=30)
                    content = resp.json()["content"]
                    st.success("✅ Todo listo para enviar")
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
                    st.stop()
                    
                # 4. Landing
                st.write("✨ **Generando** tu página de venta...")
                try:
                    wa_warm = content.get("whatsapp", {}).get("warm", "Hola! Te preparé algo especial...")
                    resp = requests.post(f"{API_URL}/generate_landing_page", json={
                        "lead_name": lead_name,
                        "product": product,
                        "agent_copy": wa_warm
                    }, timeout=30)
                    landing_url = resp.json()["url"]
                    st.success("✅ Página creada")
                except Exception as e:
                    st.warning(f"⚠️ No pude crear la página: {str(e)}")
                    landing_url = None

                status.update(label="✅ ¡Todo listo!", state="complete", expanded=False)

            # === RESULTADOS ===
            st.divider()
            st.markdown("## 🎉 Listo para vender")
            
            # WhatsApp prominente
            st.markdown("### 📱 Mensajes de WhatsApp")
            wa = content.get("whatsapp", {})
            
            tab_warm, tab_direct, tab_analytical = st.tabs(["😊 Cálido", "🎯 Directo", "📊 Con datos"])
            
            with tab_warm:
                st.info(wa.get('warm', 'Mensaje no disponible'))
                msg = urllib.parse.quote(wa.get('warm', ''))
                st.link_button("📲 Mandá este", f"https://wa.me/{lead_phone.replace('+', '').replace(' ', '')}?text={msg}", use_container_width=True)
            
            with tab_direct:
                st.warning(wa.get('direct', 'Mensaje no disponible'))
                msg = urllib.parse.quote(wa.get('direct', ''))
                st.link_button("📲 Mandá este", f"https://wa.me/{lead_phone.replace('+', '').replace(' ', '')}?text={msg}", use_container_width=True)
            
            with tab_analytical:
                st.error(wa.get('analytical', 'Mensaje no disponible'))
                msg = urllib.parse.quote(wa.get('analytical', ''))
                st.link_button("📲 Mandá este", f"https://wa.me/{lead_phone.replace('+', '').replace(' ', '')}?text={msg}", use_container_width=True)

            st.divider()

            # Otros entregables
            col_left, col_right = st.columns(2)
            
            with col_left:
                st.markdown("### 📧 Email")
                em = content.get("email", {})
                st.text_input("Asunto", em.get("subject", ""), key="email_subject")
                st.text_area("Mensaje", em.get("body", ""), height=200, key="email_body")
                
                st.markdown("### 🗣️ Qué decir en la llamada")
                script = content.get("call_script", {})
                st.markdown(f"**Apertura:** {script.get('opening', '')}")
                st.markdown(f"**Pregunta clave:** {script.get('qualifying_question', '')}")
                st.markdown(f"**Cierre:** {script.get('closing', '')}")

            with col_right:
                st.markdown("### 🎯 Plan de seguimiento")
                seq = content.get("sequence", [])
                for i, step in enumerate(seq):
                    st.markdown(f"**Día {step.get('day', i+1)}** ({step.get('channel', 'WhatsApp')}):")
                    st.caption(step.get('message', ''))
                
                if landing_url:
                    st.markdown("### 👀 Tu página de venta")
                    st.link_button("🚀 Abrir página", landing_url, use_container_width=True)
                    with st.expander("Vista previa"):
                        st.components.v1.iframe(landing_url, height=400)

    with tab2:
        st.markdown("### 🚀 Procesar varios clientes")
        st.info("📋 Subí un Excel o CSV con tus leads")
        
        uploaded = st.file_uploader("Arrastrá tu archivo acá", type=["csv", "xlsx"], key="bulk_file")
        
        if uploaded:
            import pandas as pd
            try:
                df = pd.read_csv(uploaded) if uploaded.name.endswith('.csv') else pd.read_excel(uploaded)
                st.dataframe(df.head(10), use_container_width=True)
                st.caption(f"📊 {len(df)} clientes encontrados")
                
                if st.button("🔥 Procesar todos", type="primary"):
                    st.info("🚧 Funcionalidad en desarrollo. Próximamente procesaremos todos de una!")
            except Exception as e:
                st.error(f"❌ Error leyendo archivo: {e}")

    with tab3:
        st.markdown("### 📂 Tus activos de venta")
        st.info("🎨 Subí logos, fotos de casos de éxito y material visual")
        
        uploaded_assets = st.file_uploader("Subir imágenes", accept_multiple_files=True, type=["png", "jpg", "jpeg"], key="assets")
        
        if uploaded_assets:
            st.success(f"✅ {len(uploaded_assets)} archivos subidos")
            st.caption("💾 Próximamente los usaremos en tus propuestas automáticamente")

if __name__ == "__main__":
    main()