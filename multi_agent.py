<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>InsightForge AI • The Complete AI Research Team</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&amp;family=Space+Grotesk:wght@500;600&amp;display=swap');
        :root { --primary: #667eea; }
        body { font-family: 'Inter', system_ui, sans-serif; }
        .font-display { font-family: 'Space Grotesk', 'Inter', sans-serif; }
        .gradient-text { background: linear-gradient(90deg, #667eea, #764ba2); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
        .hero-bg { background: linear-gradient(135deg, #0f172a 0%, #1e2937 100%); }
        .agent-card { transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1); }
        .agent-card:hover { transform: translateY(-8px); box-shadow: 0 20px 25px -5px rgb(0 0 0 / 0.1), 0 8px 10px -6px rgb(0 0 0 / 0.1); }
        .nav-scrolled { box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1); }
    </style>
</head>
<body class="bg-slate-950 text-slate-200">
    <!-- Navbar -->
    <nav class="bg-slate-900 border-b border-slate-800 sticky top-0 z-50">
        <div class="max-w-screen-xl mx-auto px-6 py-5 flex items-center justify-between">
            <div class="flex items-center gap-x-3">
                <div class="w-10 h-10 bg-gradient-to-br from-violet-500 to-fuchsia-500 rounded-2xl flex items-center justify-center">
                    <i class="fa-solid fa-robot text-white text-3xl"></i>
                </div>
                <div>
                    <span class="font-display text-3xl font-semibold tracking-tighter">InsightForge</span>
                    <span class="text-xs text-slate-500 block -mt-1">AI</span>
                </div>
            </div>
            
            <div class="hidden md:flex items-center gap-x-8 text-sm font-medium">
                <a href="#features" class="hover:text-white transition-colors">Features</a>
                <a href="#pricing" class="hover:text-white transition-colors">Pricing</a>
                <a href="#demo" class="hover:text-white transition-colors">Live Demo</a>
            </div>
            
            <div class="flex items-center gap-x-4">
                <a href="https://your-railway-app.railway.app" target="_blank" 
                   class="px-5 py-2.5 text-sm font-semibold rounded-3xl border border-slate-700 hover:bg-slate-800 transition-colors">
                    Log in
                </a>
                <a href="https://your-railway-app.railway.app" target="_blank"
                   class="px-6 py-2.5 bg-white text-slate-900 hover:bg-slate-100 transition-all font-semibold rounded-3xl text-sm flex items-center gap-x-2">
                    <span>Start Free Trial</span>
                    <i class="fa-solid fa-arrow-right"></i>
                </a>
            </div>
        </div>
    </nav>

    <!-- Hero -->
    <div class="hero-bg pt-20 pb-24">
        <div class="max-w-screen-xl mx-auto px-6 text-center">
            <div class="inline-flex items-center gap-x-2 bg-slate-800 text-emerald-400 text-xs font-semibold px-4 py-1.5 rounded-3xl mb-6">
                <div class="w-2 h-2 bg-emerald-400 rounded-full animate-pulse"></div>
                v2.0 — Now with Multi-Agent Team
            </div>
            
            <h1 class="text-7xl md:text-7xl font-display font-semibold tracking-tighter leading-none mb-6">
                The Complete<br>AI Research Team
            </h1>
            <p class="max-w-2xl mx-auto text-2xl text-slate-400 mb-10">
                Supervisor + Researcher + Analyst + Writer + Editor.<br>
                Professional intelligence reports in minutes, not days.
            </p>
            
            <div class="flex flex-col sm:flex-row gap-4 justify-center">
                <a href="https://your-railway-app.railway.app" target="_blank"
                   class="group px-10 py-4 bg-white hover:bg-slate-100 transition-all text-slate-900 font-semibold rounded-3xl flex items-center justify-center gap-x-3 text-lg shadow-xl shadow-violet-500/20">
                    <span>Launch App — Free Trial</span>
                    <i class="fa-solid fa-rocket group-hover:translate-x-1 transition"></i>
                </a>
                <a href="#demo" 
                   class="px-10 py-4 border border-slate-700 hover:bg-slate-800 transition-all font-semibold rounded-3xl flex items-center justify-center gap-x-3 text-lg">
                    <i class="fa-solid fa-play mr-2"></i>
                    <span>Watch 60s Demo</span>
                </a>
            </div>
            
            <div class="mt-8 flex justify-center gap-x-8 text-sm text-slate-500">
                <div class="flex items-center gap-x-2"><i class="fa-solid fa-check text-emerald-400"></i> <span>No credit card required</span></div>
                <div class="flex items-center gap-x-2"><i class="fa-solid fa-check text-emerald-400"></i> <span>Cancel anytime</span></div>
            </div>
        </div>
    </div>

    <!-- Trust Bar -->
    <div class="border-b border-slate-800 py-6">
        <div class="max-w-screen-xl mx-auto px-6">
            <div class="flex flex-wrap justify-center items-center gap-x-12 gap-y-6 opacity-70">
                <div class="text-sm font-medium">Trusted by teams at</div>
                <div class="flex items-center gap-x-8 text-xl font-semibold text-slate-400">
                    <span>Stripe</span>
                    <span>Notion</span>
                    <span>Perplexity</span>
                    <span>YC</span>
                </div>
            </div>
        </div>
    </div>

    <!-- Features -->
    <div id="features" class="max-w-screen-xl mx-auto px-6 py-24">
        <div class="text-center mb-16">
            <div class="text-violet-400 font-semibold tracking-[3px] text-sm mb-3">POWERED BY LANGGRAPH</div>
            <h2 class="text-5xl font-display font-semibold tracking-tight">A full team of AI experts,<br>working together</h2>
        </div>
        
        <div class="grid md:grid-cols-5 gap-6">
            <!-- Agent Cards -->
            <div class="agent-card bg-slate-900 border border-slate-800 rounded-3xl p-8">
                <div class="w-12 h-12 bg-violet-500/10 text-violet-400 rounded-2xl flex items-center justify-center mb-6">
                    <i class="fa-solid fa-user-tie text-3xl"></i>
                </div>
                <div class="font-semibold text-xl mb-2">Supervisor</div>
                <div class="text-slate-400 text-sm">Orchestrates the entire workflow and ensures quality at every step.</div>
            </div>
            
            <div class="agent-card bg-slate-900 border border-slate-800 rounded-3xl p-8">
                <div class="w-12 h-12 bg-blue-500/10 text-blue-400 rounded-2xl flex items-center justify-center mb-6">
                    <i class="fa-solid fa-search text-3xl"></i>
                </div>
                <div class="font-semibold text-xl mb-2">Researcher</div>
                <div class="text-slate-400 text-sm">Real-time web search + deep page analysis from authoritative sources.</div>
            </div>
            
            <div class="agent-card bg-slate-900 border border-slate-800 rounded-3xl p-8">
                <div class="w-12 h-12 bg-emerald-500/10 text-emerald-400 rounded-2xl flex items-center justify-center mb-6">
                    <i class="fa-solid fa-chart-line text-3xl"></i>
                </div>
                <div class="font-semibold text-xl mb-2">Analyst</div>
                <div class="text-slate-400 text-sm">Extracts trends, risks, opportunities, and quantifiable insights.</div>
            </div>
            
            <div class="agent-card bg-slate-900 border border-slate-800 rounded-3xl p-8">
                <div class="w-12 h-12 bg-amber-500/10 text-amber-400 rounded-2xl flex items-center justify-center mb-6">
                    <i class="fa-solid fa-pen-fancy text-3xl"></i>
                </div>
                <div class="font-semibold text-xl mb-2">Writer</div>
                <div class="text-slate-400 text-sm">Crafts executive-ready reports with perfect structure and tone.</div>
            </div>
            
            <div class="agent-card bg-slate-900 border border-slate-800 rounded-3xl p-8">
                <div class="w-12 h-12 bg-rose-500/10 text-rose-400 rounded-2xl flex items-center justify-center mb-6">
                    <i class="fa-solid fa-check-double text-3xl"></i>
                </div>
                <div class="font-semibold text-xl mb-2">Editor</div>
                <div class="text-slate-400 text-sm">Final polish, fact-checking, and strategic recommendations.</div>
            </div>
        </div>
    </div>

    <!-- Demo Section -->
    <div id="demo" class="bg-slate-900 py-20 border-y border-slate-800">
        <div class="max-w-screen-xl mx-auto px-6">
            <div class="grid md:grid-cols-12 gap-12 items-center">
                <div class="md:col-span-5">
                    <div class="sticky top-24">
                        <div class="uppercase tracking-[2px] text-xs font-semibold text-violet-400 mb-3">LIVE DEMO</div>
                        <h3 class="text-5xl font-display font-semibold tracking-tight leading-none mb-6">See the team<br>in action</h3>
                        <p class="text-xl text-slate-400">Watch how 5 specialized agents collaborate to deliver a report that would take a human analyst 6+ hours.</p>
                        
                        <div class="mt-10">
                            <a href="https://your-railway-app.railway.app" target="_blank"
                               class="inline-flex items-center gap-x-3 px-8 py-4 bg-white text-slate-900 font-semibold rounded-3xl hover:bg-slate-100 transition-all">
                                <span>Try it now — 3 free reports</span>
                            </a>
                        </div>
                    </div>
                </div>
                
                <div class="md:col-span-7 bg-slate-950 border border-slate-800 rounded-3xl p-8 font-mono text-sm">
                    <div class="flex items-center gap-x-3 mb-6 text-emerald-400">
                        <i class="fa-solid fa-play"></i>
                        <span class="font-semibold">Multi-Agent Execution Log</span>
                    </div>
                    <div class="space-y-4 text-slate-400">
                        <div><span class="text-emerald-400">[00:02]</span> Supervisor: Routing task to Researcher</div>
                        <div><span class="text-emerald-400">[00:18]</span> Researcher: 47 sources found • 12 pages browsed</div>
                        <div><span class="text-emerald-400">[01:04]</span> Analyst: 9 key insights extracted • 3 risks identified</div>
                        <div><span class="text-emerald-400">[02:31]</span> Writer: Draft report (2,847 words) complete</div>
                        <div><span class="text-emerald-400">[03:47]</span> Editor: Final report approved • Quality 94%</div>
                        <div class="pt-4 border-t border-slate-800 text-emerald-400 font-semibold">✅ Report delivered in 3 minutes 47 seconds</div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Pricing -->
    <div id="pricing" class="max-w-screen-xl mx-auto px-6 py-24">
        <div class="text-center mb-12">
            <h2 class="text-5xl font-display font-semibold tracking-tight">Simple, transparent pricing</h2>
            <p class="text-xl text-slate-400 mt-4">Start free. Scale when you need to.</p>
        </div>
        
        <div class="grid md:grid-cols-3 gap-8 max-w-5xl mx-auto">
            <!-- Free -->
            <div class="bg-slate-900 border border-slate-700 rounded-3xl p-9">
                <div class="font-semibold text-xl">Starter</div>
                <div class="mt-6">
                    <span class="text-6xl font-display font-semibold">$0</span>
                    <span class="text-slate-500">/mo</span>
                </div>
                <div class="mt-8 space-y-4 text-sm">
                    <div class="flex gap-x-3"><i class="fa-solid fa-check text-emerald-400 mt-1"></i> <span>3 reports per month</span></div>
                    <div class="flex gap-x-3"><i class="fa-solid fa-check text-emerald-400 mt-1"></i> <span>Single agent mode</span></div>
                    <div class="flex gap-x-3"><i class="fa-solid fa-check text-emerald-400 mt-1"></i> <span>PDF + Markdown export</span></div>
                </div>
                <a href="https://your-railway-app.railway.app" target="_blank"
                   class="mt-10 block w-full py-3.5 text-center border border-slate-600 hover:bg-slate-800 rounded-3xl font-semibold transition-colors">Get started free</a>
            </div>
            
            <!-- Pro -->
            <div class="bg-white text-slate-900 rounded-3xl p-9 relative ring-1 ring-offset-8 ring-offset-slate-950 ring-violet-500 scale-[1.02]">
                <div class="absolute -top-4 right-8 bg-violet-500 text-white text-xs font-bold px-5 py-1 rounded-3xl">MOST POPULAR</div>
                <div class="font-semibold text-xl">Professional</div>
                <div class="mt-6">
                    <span class="text-6xl font-display font-semibold">$49</span>
                    <span class="text-slate-500">/mo</span>
                </div>
                <div class="mt-8 space-y-4 text-sm">
                    <div class="flex gap-x-3"><i class="fa-solid fa-check text-emerald-500 mt-1"></i> <span>Unlimited reports</span></div>
                    <div class="flex gap-x-3"><i class="fa-solid fa-check text-emerald-500 mt-1"></i> <span>Full Multi-Agent Team</span></div>
                    <div class="flex gap-x-3"><i class="fa-solid fa-check text-emerald-500 mt-1"></i> <span>API access + history</span></div>
                    <div class="flex gap-x-3"><i class="fa-solid fa-check text-emerald-500 mt-1"></i> <span>Priority support</span></div>
                    <div class="flex gap-x-3"><i class="fa-solid fa-check text-emerald-500 mt-1"></i> <span>White-label option</span></div>
                </div>
                <a href="https://your-railway-app.railway.app" target="_blank"
                   class="mt-10 block w-full py-3.5 bg-slate-900 hover:bg-black text-white text-center rounded-3xl font-semibold transition-colors">Start 14-day trial</a>
            </div>
            
            <!-- Enterprise -->
            <div class="bg-slate-900 border border-slate-700 rounded-3xl p-9">
                <div class="font-semibold text-xl">Enterprise</div>
                <div class="mt-6">
                    <span class="text-6xl font-display font-semibold">Custom</span>
                </div>
                <div class="mt-8 space-y-4 text-sm">
                    <div class="flex gap-x-3"><i class="fa-solid fa-check text-emerald-400 mt-1"></i> <span>Everything in Pro</span></div>
                    <div class="flex gap-x-3"><i class="fa-solid fa-check text-emerald-400 mt-1"></i> <span>Dedicated infrastructure</span></div>
                    <div class="flex gap-x-3"><i class="fa-solid fa-check text-emerald-400 mt-1"></i> <span>SSO + advanced security</span></div>
                    <div class="flex gap-x-3"><i class="fa-solid fa-check text-emerald-400 mt-1"></i> <span>Custom agent fine-tuning</span></div>
                    <div class="flex gap-x-3"><i class="fa-solid fa-check text-emerald-400 mt-1"></i> <span>Volume discounts</span></div>
                </div>
                <a href="#" class="mt-10 block w-full py-3.5 border border-slate-600 hover:bg-slate-800 rounded-3xl font-semibold text-center transition-colors">Contact sales</a>
            </div>
        </div>
    </div>

    <!-- Final CTA -->
    <div class="bg-gradient-to-br from-violet-600 to-fuchsia-600 py-20 text-center">
        <div class="max-w-xl mx-auto px-6">
            <h2 class="text-5xl font-display font-semibold tracking-tight text-white">Ready to 10x your research output?</h2>
            <p class="text-violet-200 mt-4 text-xl">Join hundreds of founders, consultants, and analysts already using InsightForge.</p>
            
            <a href="https://your-railway-app.railway.app" target="_blank"
               class="mt-10 inline-flex items-center gap-x-4 bg-white text-slate-900 px-12 py-4 rounded-3xl font-semibold text-xl hover:bg-slate-100 transition-all shadow-2xl">
                Start Free Trial <i class="fa-solid fa-arrow-right-long ml-2"></i>
            </a>
            <div class="text-xs text-violet-200 mt-4">No credit card required • Cancel anytime</div>
        </div>
    </div>

    <footer class="bg-slate-900 py-16 text-center text-sm text-slate-500">
        <div class="max-w-screen-xl mx-auto px-6">
            © 2026 InsightForge AI. All rights reserved. • Built with ❤️ using LangGraph, Streamlit &amp; Stripe<br>
            This landing page is ready to host on Vercel or Netlify.
        </div>
    </footer>
</body>
</html>