import re
import os

file_path = "c:/Diversos/TI/Trabalhos/2026/06-Junio/Estruturação/projeto/index22.html"
out_path = "c:/Diversos/TI/Trabalhos/2026/06-Junio/Estruturação/projeto/index23.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

replacement = """    <!-- Nova Dobra: Trust Generation -->
    <section id="trust-section" class="relative z-20 bg-[#000000] pt-32 pb-24 md:pt-48 md:pb-32 min-[1500px]:pt-64 min-[1500px]:pb-48 overflow-hidden flashlight-zone-dark flashlight-zone" onmousemove="this.style.setProperty('--mouse-x', (event.clientX - this.getBoundingClientRect().left) + 'px'); this.style.setProperty('--mouse-y', (event.clientY - this.getBoundingClientRect().top) + 'px');">
        
        <!-- Subtle Ambient Glow matching hero blue -->
        <div class="absolute top-0 left-1/2 -translate-x-1/2 w-[800px] h-[600px] bg-primary/20 rounded-full blur-[120px] pointer-events-none opacity-50 mix-blend-screen"></div>

        <div class="max-w-[1440px] mx-auto px-6 md:px-16 lg:px-24 relative z-10">
            <div class="flex flex-col items-center text-center max-w-[1200px] mx-auto">
                
                <!-- Conteúdo -->
                <div class="flex flex-col items-center w-full mb-16 md:mb-24 min-[1500px]:mb-32">
                    <div class="reveal delay-100 mb-8 md:mb-10 inline-flex items-center gap-3 px-5 py-2.5 rounded-full glass-surface border border-white/10 shadow-[0_4px_20px_rgba(0,0,0,0.4)] transition-all duration-500 hover:border-primary/40 hover:shadow-[0_0_30px_rgba(93,131,202,0.2)]">
                        <span class="relative flex h-2.5 w-2.5">
                            <span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-primary-hover opacity-75"></span>
                            <span class="relative inline-flex rounded-full h-2.5 w-2.5 bg-primary-hover"></span>
                        </span>
                        <span class="text-[11px] font-mono font-bold uppercase tracking-[0.2em] text-white/90">Sistema Ativo</span>
                    </div>
                    
                    <h2 class="trust-title text-5xl md:text-7xl lg:text-[5.5rem] min-[1500px]:text-[6.5rem] font-semibold tracking-tighter leading-[0.95] text-white mb-8 min-[1500px]:mb-10 text-glow">
                        <span class="text-reveal-wrapper block"><span class="text-reveal-content">Segurança que trabalha</span></span>
                        <span class="text-reveal-wrapper block mt-2 md:mt-4">
                            <span class="text-reveal-content delay-200 text-transparent bg-clip-text bg-gradient-to-r from-primary-hover via-[#8ba9dc] to-white/80 pb-2">24 horas por você.</span>
                        </span>
                    </h2>
                    
                    <p class="reveal delay-300 text-lg md:text-xl min-[1500px]:text-2xl text-secondary leading-relaxed max-w-3xl font-light">
                        Com mais de <span class="font-medium text-white">10 anos de mercado</span>, nossa equipe especializada garante um monitoramento contínuo e preventivo. Atendimento local com resposta rápida para que o seu patrimônio nunca fique desprotegido.
                    </p>
                </div>

                <!-- Grid de Indicadores Premium -->
                <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 md:gap-8 w-full">
                    <!-- Stat 1 -->
                    <div class="reveal delay-100 h-full w-full">
                        <div class="p-8 md:p-10 min-[1500px]:p-12 rounded-[2.5rem] bg-[#111111]/80 backdrop-blur-xl border border-white/5 hover:border-primary-hover/30 transition-all duration-700 group relative overflow-hidden flex flex-col items-center justify-center text-center shadow-2xl hover:-translate-y-2 hover:shadow-[0_20px_40px_rgba(93,131,202,0.1)] h-full w-full">
                            <div class="absolute inset-0 bg-gradient-to-b from-primary-hover/0 to-primary-hover/5 opacity-0 group-hover:opacity-100 transition-opacity duration-700"></div>
                            
                            <div class="w-16 h-16 rounded-full bg-white/5 flex items-center justify-center mb-6 min-[1500px]:mb-8 group-hover:bg-primary/20 transition-colors duration-500 relative z-10 border border-white/5 group-hover:border-primary/30">
                                <iconify-icon icon="solar:users-group-two-rounded-bold-duotone" class="text-3xl min-[1500px]:text-4xl text-primary-hover/70 group-hover:text-primary-hover transition-colors duration-500 group-hover:scale-110"></iconify-icon>
                            </div>
                            
                            <h3 class="text-5xl md:text-6xl min-[1500px]:text-7xl font-semibold text-white tracking-tighter mb-3 min-[1500px]:mb-4 relative z-10">+500</h3>
                            <p class="text-[10px] md:text-xs font-mono font-bold tracking-[0.2em] text-white/50 group-hover:text-white/90 transition-colors duration-500 uppercase relative z-10">Clientes Atendidos</p>
                        </div>
                    </div>
                    
                    <!-- Stat 2 -->
                    <div class="reveal delay-200 h-full w-full">
                        <div class="p-8 md:p-10 min-[1500px]:p-12 rounded-[2.5rem] bg-[#111111]/80 backdrop-blur-xl border border-white/5 hover:border-primary-hover/30 transition-all duration-700 group relative overflow-hidden flex flex-col items-center justify-center text-center shadow-2xl hover:-translate-y-2 hover:shadow-[0_20px_40px_rgba(93,131,202,0.1)] h-full w-full">
                            <div class="absolute inset-0 bg-gradient-to-b from-primary-hover/0 to-primary-hover/5 opacity-0 group-hover:opacity-100 transition-opacity duration-700"></div>
                            
                            <div class="w-16 h-16 rounded-full bg-white/5 flex items-center justify-center mb-6 min-[1500px]:mb-8 group-hover:bg-primary/20 transition-colors duration-500 relative z-10 border border-white/5 group-hover:border-primary/30">
                                <iconify-icon icon="solar:camera-bold-duotone" class="text-3xl min-[1500px]:text-4xl text-primary-hover/70 group-hover:text-primary-hover transition-colors duration-500 group-hover:scale-110"></iconify-icon>
                            </div>
                            
                            <h3 class="text-5xl md:text-6xl min-[1500px]:text-7xl font-semibold text-white tracking-tighter mb-3 min-[1500px]:mb-4 relative z-10">+3.000</h3>
                            <p class="text-[10px] md:text-xs font-mono font-bold tracking-[0.2em] text-white/50 group-hover:text-white/90 transition-colors duration-500 uppercase relative z-10">Equipamentos Instalados</p>
                        </div>
                    </div>

                    <!-- Stat 3 -->
                    <div class="reveal delay-300 h-full w-full">
                        <div class="p-8 md:p-10 min-[1500px]:p-12 rounded-[2.5rem] bg-[#111111]/80 backdrop-blur-xl border border-white/5 hover:border-primary-hover/30 transition-all duration-700 group relative overflow-hidden flex flex-col items-center justify-center text-center shadow-2xl hover:-translate-y-2 hover:shadow-[0_20px_40px_rgba(93,131,202,0.1)] h-full w-full">
                            <div class="absolute inset-0 bg-gradient-to-b from-primary-hover/0 to-primary-hover/5 opacity-0 group-hover:opacity-100 transition-opacity duration-700"></div>
                            
                            <div class="w-16 h-16 rounded-full bg-white/5 flex items-center justify-center mb-6 min-[1500px]:mb-8 group-hover:bg-primary/20 transition-colors duration-500 relative z-10 border border-white/5 group-hover:border-primary/30">
                                <iconify-icon icon="solar:history-bold-duotone" class="text-3xl min-[1500px]:text-4xl text-primary-hover/70 group-hover:text-primary-hover transition-colors duration-500 group-hover:scale-110"></iconify-icon>
                            </div>
                            
                            <h3 class="text-5xl md:text-6xl min-[1500px]:text-7xl font-semibold text-white tracking-tighter mb-3 min-[1500px]:mb-4 relative z-10">24/7</h3>
                            <p class="text-[10px] md:text-xs font-mono font-bold tracking-[0.2em] text-white/50 group-hover:text-white/90 transition-colors duration-500 uppercase relative z-10">Monitoramento Contínuo</p>
                        </div>
                    </div>

                    <!-- Stat 4 -->
                    <div class="reveal delay-400 h-full w-full">
                        <div class="p-8 md:p-10 min-[1500px]:p-12 rounded-[2.5rem] bg-[#111111]/80 backdrop-blur-xl border border-white/5 hover:border-primary-hover/30 transition-all duration-700 group relative overflow-hidden flex flex-col items-center justify-center text-center shadow-2xl hover:-translate-y-2 hover:shadow-[0_20px_40px_rgba(93,131,202,0.1)] h-full w-full">
                            <div class="absolute inset-0 bg-gradient-to-b from-primary-hover/0 to-primary-hover/5 opacity-0 group-hover:opacity-100 transition-opacity duration-700"></div>
                            
                            <div class="w-16 h-16 rounded-full bg-white/5 flex items-center justify-center mb-6 min-[1500px]:mb-8 group-hover:bg-primary/20 transition-colors duration-500 relative z-10 border border-white/5 group-hover:border-primary/30">
                                <iconify-icon icon="solar:star-fall-minimalistic-2-bold-duotone" class="text-3xl min-[1500px]:text-4xl text-primary-hover/70 group-hover:text-primary-hover transition-colors duration-500 group-hover:scale-110"></iconify-icon>
                            </div>
                            
                            <h3 class="text-5xl md:text-6xl min-[1500px]:text-7xl font-semibold text-white tracking-tighter mb-3 min-[1500px]:mb-4 relative z-10">98%</h3>
                            <p class="text-[10px] md:text-xs font-mono font-bold tracking-[0.2em] text-white/50 group-hover:text-white/90 transition-colors duration-500 uppercase relative z-10">Satisfação Aprovada</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Content Mockup Redesigned -->
    <section class="min-h-screen bg-[#050505] flex items-center justify-center relative z-20 overflow-hidden py-32 border-t border-white/5">
        
        <!-- Animated Background Grids from DS3 adapted for dark -->
        <div class="absolute inset-0 pointer-events-none opacity-[0.03]" style="background-size: 40px 40px; background-image: linear-gradient(to right, rgba(255, 255, 255, 1) 1px, transparent 1px), linear-gradient(to bottom, rgba(255, 255, 255, 1) 1px, transparent 1px);"></div>
        
        <div class="max-w-5xl mx-auto text-center px-6 relative z-10">
            <div class="reveal">
                <p class="text-[11px] font-mono font-bold uppercase tracking-[0.3em] text-primary-hover mb-8 flex items-center justify-center gap-4">
                    <span class="w-16 h-px bg-gradient-to-r from-transparent to-primary-hover/50"></span>
                    Integração Universal
                    <span class="w-16 h-px bg-gradient-to-l from-transparent to-primary-hover/50"></span>
                </p>
                
                <h2 class="text-5xl md:text-7xl lg:text-[5.5rem] min-[1500px]:text-[6.5rem] font-semibold text-white tracking-tighter leading-[0.95] mb-12">
                    <span class="text-reveal-wrapper block"><span class="text-reveal-content delay-100">A inteligência por</span></span>
                    <span class="text-reveal-wrapper block"><span class="text-reveal-content delay-200">trás da lente.</span></span>
                    <span class="text-reveal-wrapper block mt-4 md:mt-6">
                        <span class="text-reveal-content delay-300 transparent-text cursor-default font-bold text-white/30" style="color: transparent; -webkit-text-stroke: 1px rgba(255, 255, 255, 0.2); transition: all 0.5s ease;" onmouseover="this.style.color='rgba(255,255,255,0.9)'; this.style.webkitTextStroke='1px transparent'; this.style.textShadow='0 0 30px rgba(255,255,255,0.6)';" onmouseout="this.style.color='transparent'; this.style.webkitTextStroke='1px rgba(255, 255, 255, 0.2)'; this.style.textShadow='none';">Construído para escala global.</span>
                    </span>
                </h2>
                
                <div class="pt-8 flex justify-center reveal delay-500">
                    <button class="beam-button bg-white text-black hover:bg-stone-200 px-8 py-4 rounded-full text-xs font-bold uppercase tracking-widest transition-colors flex items-center gap-3 group shadow-[0_0_40px_rgba(255,255,255,0.15)] hover:scale-105 duration-500">
                        Descubra a Tecnologia
                        <iconify-icon icon="solar:arrow-right-line-duotone" class="text-lg group-hover:translate-x-1 transition-transform"></iconify-icon>
                    </button>
                </div>
            </div>
        </div>
    </section>
"""

new_content = re.sub(r'    <!-- Nova Dobra: Trust Generation -->.*?<!-- CDNs -->', replacement + '    <!-- CDNs -->', content, flags=re.DOTALL)

with open(out_path, "w", encoding="utf-8") as f:
    f.write(new_content)
