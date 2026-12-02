import json

def generate_dynamic_landing_page(lead_name, offer_details, agent_copy):
    """
    Generates a high-end, 'Gamma-style' presentation landing page.
    Features: Dark mode, slide transitions, glassmorphism, and dynamic content.
    """
    
    # Extract key elements from agent copy (assuming JSON structure or parsing text)
    # For now, we'll wrap the text in a nice container.
    
    product_name = offer_details.get("product", "Solución Premium")
    
    html_template = f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Propuesta Exclusiva para {lead_name}</title>
        <script src="https://cdn.tailwindcss.com"></script>
        <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap" rel="stylesheet">
        <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js"></script>
        <style>
            body {{
                font-family: 'Outfit', sans-serif;
                background-color: #0f0f11;
                color: #ffffff;
                overflow-x: hidden;
            }}
            
            .glass-card {{
                background: rgba(255, 255, 255, 0.03);
                backdrop-filter: blur(10px);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 24px;
            }}
            
            .gradient-text {{
                background: linear-gradient(135deg, #a855f7 0%, #ec4899 100%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }}
            
            .slide {{
                min-height: 100vh;
                display: flex;
                flex-direction: column;
                justify-content: center;
                align-items: center;
                padding: 2rem;
                opacity: 0;
                transform: translateY(50px);
                transition: all 0.8s cubic-bezier(0.16, 1, 0.3, 1);
            }}
            
            .slide.active {{
                opacity: 1;
                transform: translateY(0);
            }}
            
            .blob {{
                position: absolute;
                filter: blur(80px);
                z-index: -1;
                opacity: 0.4;
                animation: float 10s infinite ease-in-out;
            }}
            
            @keyframes float {{
                0%, 100% {{ transform: translate(0, 0); }}
                50% {{ transform: translate(30px, -30px); }}
            }}
            
            .btn-primary {{
                background: linear-gradient(135deg, #a855f7 0%, #ec4899 100%);
                transition: transform 0.2s, box-shadow 0.2s;
            }}
            
            .btn-primary:hover {{
                transform: scale(1.05);
                box-shadow: 0 0 30px rgba(168, 85, 247, 0.4);
            }}
        </style>
    </head>
    <body class="antialiased">

        <!-- Background Blobs -->
        <div class="blob bg-purple-600 w-96 h-96 rounded-full top-0 left-0"></div>
        <div class="blob bg-pink-600 w-96 h-96 rounded-full bottom-0 right-0 animation-delay-2000"></div>

        <!-- Slide 1: The Hook -->
        <section class="slide active" id="slide-1">
            <div class="glass-card p-12 max-w-4xl w-full text-center relative overflow-hidden">
                <div class="absolute top-0 left-0 w-full h-2 bg-gradient-to-r from-purple-500 to-pink-500"></div>
                <h2 class="text-xl text-gray-400 mb-4 tracking-widest uppercase">Propuesta Confidencial</h2>
                <h1 class="text-6xl font-bold mb-8 leading-tight">
                    Hola, {lead_name}. <br>
                    <span class="gradient-text">Tenemos que hablar.</span>
                </h1>
                <p class="text-2xl text-gray-300 mb-12 max-w-2xl mx-auto">
                    Hemos analizado tu presencia digital y encontramos una oportunidad que no puedes dejar pasar.
                </p>
                <button onclick="nextSlide(2)" class="btn-primary px-8 py-4 rounded-full text-xl font-bold flex items-center gap-3 mx-auto">
                    Descubrir la Estrategia
                    <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 14l-7 7m0 0l-7-7m7 7V3" />
                    </svg>
                </button>
            </div>
        </section>

        <!-- Slide 2: The Analysis (Sherlock) -->
        <section class="slide" id="slide-2">
            <div class="glass-card p-10 max-w-5xl w-full flex flex-col md:flex-row gap-10 items-center">
                <div class="w-full md:w-1/2">
                    <h3 class="text-3xl font-bold mb-6 text-purple-400">Lo que vimos en tu negocio</h3>
                    <div class="space-y-4 text-lg text-gray-300">
                        <div class="flex items-start gap-3">
                            <span class="text-pink-500 text-2xl">⚡</span>
                            <p>Tu potencial es enorme, pero tu mensaje no está llegando a la gente correcta.</p>
                        </div>
                        <div class="flex items-start gap-3">
                            <span class="text-pink-500 text-2xl">🔍</span>
                            <p>Tus competidores están usando estrategias que tú estás ignorando.</p>
                        </div>
                        <div class="flex items-start gap-3">
                            <span class="text-pink-500 text-2xl">💎</span>
                            <p>Tienes un producto de calidad ({product_name}), pero le falta el "brillo" digital.</p>
                        </div>
                    </div>
                </div>
                <div class="w-full md:w-1/2 bg-black/40 rounded-xl p-6 border border-white/10">
                    <h4 class="text-sm text-gray-500 uppercase mb-4">Análisis de IA</h4>
                    <p class="italic text-gray-400">"{agent_copy[:300]}..."</p>
                </div>
            </div>
            <button onclick="nextSlide(3)" class="mt-12 text-gray-400 hover:text-white transition-colors flex flex-col items-center gap-2">
                <span>Ver la Solución</span>
                <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6 animate-bounce" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 14l-7 7m0 0l-7-7m7 7V3" />
                </svg>
            </button>
        </section>

        <!-- Slide 3: The Offer (Da Vinci) -->
        <section class="slide" id="slide-3">
            <div class="glass-card p-12 max-w-4xl w-full text-center">
                <h2 class="text-5xl font-bold mb-8">Nuestra Propuesta: <span class="gradient-text">{product_name}</span></h2>
                
                <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-12">
                    <div class="bg-white/5 p-6 rounded-xl hover:bg-white/10 transition-all cursor-pointer border border-white/5">
                        <div class="text-4xl mb-4">🚀</div>
                        <h3 class="text-xl font-bold mb-2">Impacto Inmediato</h3>
                        <p class="text-sm text-gray-400">Resultados visibles en los primeros 14 días.</p>
                    </div>
                    <div class="bg-white/5 p-6 rounded-xl hover:bg-white/10 transition-all cursor-pointer border border-white/5">
                        <div class="text-4xl mb-4">🤖</div>
                        <h3 class="text-xl font-bold mb-2">Automatización Total</h3>
                        <p class="text-sm text-gray-400">Tu negocio vende mientras duermes.</p>
                    </div>
                    <div class="bg-white/5 p-6 rounded-xl hover:bg-white/10 transition-all cursor-pointer border border-white/5">
                        <div class="text-4xl mb-4">🎨</div>
                        <h3 class="text-xl font-bold mb-2">Diseño Premium</h3>
                        <p class="text-sm text-gray-400">Estética que enamora a primera vista.</p>
                    </div>
                </div>

                <div class="bg-gradient-to-r from-purple-900/50 to-pink-900/50 p-8 rounded-2xl border border-purple-500/30">
                    <p class="text-2xl font-bold mb-2">Oferta Especial (Solo por 24hs)</p>
                    <p class="text-gray-300 mb-6">Acceso completo al sistema Bubbala Neuro-Sales.</p>
                    <a href="https://wa.me/?text=Hola,%20vi%20la%20propuesta%20y%20quiero%20empezar%20ya." target="_blank" class="btn-primary px-10 py-5 rounded-full text-2xl font-bold inline-block hover:scale-105 transition-transform mb-4">
                        QUIERO EMPEZAR AHORA 🚀
                    </a>
                    <br>
                    <button onclick="downloadSlide()" class="text-gray-400 hover:text-white underline text-sm">
                        📸 Descargar Tarjeta para WhatsApp
                    </button>
                </div>
            </div>
        </section>

        <script src="https://html2canvas.hertzen.com/dist/html2canvas.min.js"></script>
        <script>
            function nextSlide(slideNumber) {{
                // Hide all slides
                document.querySelectorAll('.slide').forEach(el => {{
                    el.classList.remove('active');
                    el.style.display = 'none'; // Force hide to prevent scroll
                }});
                
                // Show target slide
                const target = document.getElementById('slide-' + slideNumber);
                if (target) {{
                    target.style.display = 'flex';
                    // Small delay to allow display:flex to apply before adding opacity class
                    setTimeout(() => {{
                        target.classList.add('active');
                    }}, 50);
                }}
            }}

            function downloadSlide() {{
                const activeSlide = document.querySelector('.slide.active .glass-card');
                if (activeSlide) {{
                    html2canvas(activeSlide, {{
                        backgroundColor: null,
                        scale: 2
                    }}).then(canvas => {{
                        const link = document.createElement('a');
                        link.download = 'propuesta_bubbala.png';
                        link.href = canvas.toDataURL();
                        link.click();
                    }});
                }}
            }}

            // Initialize
            document.addEventListener('DOMContentLoaded', () => {{
                nextSlide(1);
            }});
        </script>
    </body>
    </html>
    """
    return html_template
