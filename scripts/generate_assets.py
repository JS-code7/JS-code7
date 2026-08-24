#!/usr/bin/env python3
"""Generate deterministic, GitHub-friendly SVG assets for the profile."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
GENERATED = ROOT / "generated"


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def banner() -> None:
    write(
        ASSETS / "profile-banner.svg",
        '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 420" role="img" aria-labelledby="title desc">
<title id="title">Jeet Soni — AI and intelligent systems</title>
<desc id="desc">Dark technical profile banner showing AI, retrieval, security and product engineering themes.</desc>
<defs>
  <linearGradient id="bg" x1="0" x2="1">
    <stop offset="0" stop-color="#0D1117"/>
    <stop offset="1" stop-color="#161B22"/>
  </linearGradient>
  <linearGradient id="glow" x1="0" x2="1">
    <stop offset="0" stop-color="#58A6FF"/>
    <stop offset="1" stop-color="#A371F7"/>
  </linearGradient>
  <pattern id="grid" width="48" height="48" patternUnits="userSpaceOnUse">
    <path d="M48 0H0V48" fill="none" stroke="#30363D" stroke-width="1" opacity=".35"/>
  </pattern>
</defs>
<rect width="1600" height="420" rx="28" fill="url(#bg)"/>
<rect x="24" y="24" width="1552" height="372" rx="22" fill="url(#grid)" opacity=".7"/>
<circle cx="1375" cy="78" r="220" fill="#58A6FF" opacity=".08"/>
<circle cx="1460" cy="350" r="180" fill="#A371F7" opacity=".08"/>
<path d="M1070 92 C1190 18, 1300 150, 1430 92 S1570 168, 1600 126" fill="none" stroke="url(#glow)" stroke-width="3" opacity=".8"/>
<text x="86" y="145" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="64" font-weight="700" fill="#F0F6FC">Jeet Soni</text>
<text x="88" y="204" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="30" font-weight="600" fill="#58A6FF">AI / ML Builder • Software Engineer</text>
<text x="88" y="258" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="22" fill="#8B949E">Intelligent systems • RAG • Search • Security • Product Engineering</text>
<g font-family="Inter,Segoe UI,Arial,sans-serif" font-size="18" font-weight="600">
  <rect x="88" y="306" width="160" height="48" rx="24" fill="#161B22" stroke="#30363D"/>
  <text x="168" y="337" text-anchor="middle" fill="#F0F6FC">AI / GenAI</text>
  <rect x="264" y="306" width="160" height="48" rx="24" fill="#161B22" stroke="#30363D"/>
  <text x="344" y="337" text-anchor="middle" fill="#F0F6FC">RAG / Search</text>
  <rect x="440" y="306" width="154" height="48" rx="24" fill="#161B22" stroke="#30363D"/>
  <text x="517" y="337" text-anchor="middle" fill="#F0F6FC">Security</text>
  <rect x="610" y="306" width="204" height="48" rx="24" fill="#161B22" stroke="#30363D"/>
  <text x="712" y="337" text-anchor="middle" fill="#F0F6FC">Product Engineering</text>
</g>
</svg>''',
    )


def architecture() -> None:
    write(
        ASSETS / "architecture.svg",
        '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 460" role="img" aria-labelledby="title desc">
<title id="title">Jeet Soni systems architecture model</title>
<desc id="desc">Conceptual flow from problem to data, routing, execution, validation, observability and outcome.</desc>
<defs>
  <linearGradient id="node" x1="0" x2="1">
    <stop offset="0" stop-color="#161B22"/>
    <stop offset="1" stop-color="#1F2937"/>
  </linearGradient>
  <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
    <feDropShadow dx="0" dy="8" stdDeviation="9" flood-color="#000" flood-opacity=".25"/>
  </filter>
</defs>
<rect width="1200" height="460" rx="28" fill="#0D1117"/>
<text x="60" y="70" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="30" font-weight="700" fill="#F0F6FC">How I build systems</text>
<text x="60" y="106" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="18" fill="#8B949E">Make the critical path visible: evidence, decisions, execution, verification.</text>
<g font-family="Inter,Segoe UI,Arial,sans-serif" text-anchor="middle">
  <g filter="url(#shadow)">
    <rect x="55" y="175" width="132" height="74" rx="16" fill="url(#node)" stroke="#58A6FF"/>
    <text x="121" y="205" font-size="18" font-weight="700" fill="#F0F6FC">Problem</text>
    <text x="121" y="229" font-size="14" fill="#8B949E">constraints</text>
    <rect x="215" y="175" width="132" height="74" rx="16" fill="url(#node)" stroke="#58A6FF"/>
    <text x="281" y="205" font-size="18" font-weight="700" fill="#F0F6FC">Data</text>
    <text x="281" y="229" font-size="14" fill="#8B949E">retrieval</text>
    <rect x="375" y="175" width="132" height="74" rx="16" fill="url(#node)" stroke="#A371F7"/>
    <text x="441" y="205" font-size="18" font-weight="700" fill="#F0F6FC">Routing</text>
    <text x="441" y="229" font-size="14" fill="#8B949E">decision</text>
    <rect x="535" y="175" width="132" height="74" rx="16" fill="url(#node)" stroke="#A371F7"/>
    <text x="601" y="205" font-size="18" font-weight="700" fill="#F0F6FC">Execution</text>
    <text x="601" y="229" font-size="14" fill="#8B949E">service</text>
    <rect x="695" y="175" width="132" height="74" rx="16" fill="url(#node)" stroke="#3FB950"/>
    <text x="761" y="205" font-size="18" font-weight="700" fill="#F0F6FC">Validate</text>
    <text x="761" y="229" font-size="14" fill="#8B949E">grounding</text>
    <rect x="855" y="175" width="132" height="74" rx="16" fill="url(#node)" stroke="#3FB950"/>
    <text x="921" y="205" font-size="18" font-weight="700" fill="#F0F6FC">Observe</text>
    <text x="921" y="229" font-size="14" fill="#8B949E">metrics</text>
    <rect x="1015" y="175" width="132" height="74" rx="16" fill="url(#node)" stroke="#58A6FF"/>
    <text x="1081" y="205" font-size="18" font-weight="700" fill="#F0F6FC">Outcome</text>
    <text x="1081" y="229" font-size="14" fill="#8B949E">user value</text>
  </g>
  <g stroke="#64748B" stroke-width="2" fill="none">
    <path d="M187 212H215"/>
    <path d="M347 212H375"/>
    <path d="M507 212H535"/>
    <path d="M667 212H695"/>
    <path d="M827 212H855"/>
    <path d="M987 212H1015"/>
  </g>
  <g fill="#64748B">
    <path d="M208 207l7 5-7 5z"/>
    <path d="M368 207l7 5-7 5z"/>
    <path d="M528 207l7 5-7 5z"/>
    <path d="M688 207l7 5-7 5z"/>
    <path d="M848 207l7 5-7 5z"/>
    <path d="M1008 207l7 5-7 5z"/>
  </g>
</g>
<text x="600" y="350" text-anchor="middle" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="18" fill="#8B949E">The loop continues: feedback → iteration → better system boundaries.</text>
</svg>''',
    )


def ai_stack() -> None:
    write(
        ASSETS / "ai-stack.svg",
        '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 360" role="img" aria-labelledby="title desc">
<title id="title">Jeet Soni AI engineering stack</title>
<desc id="desc">AI stack categories: voice, retrieval, models, APIs and product layer.</desc>
<rect width="1100" height="360" rx="28" fill="#0D1117"/>
<text x="55" y="68" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="28" font-weight="700" fill="#F0F6FC">AI engineering stack</text>
<g font-family="Inter,Segoe UI,Arial,sans-serif">
  <g>
    <rect x="55" y="100" width="190" height="190" rx="18" fill="#161B22" stroke="#30363D"/>
    <text x="75" y="132" font-size="18" font-weight="700" fill="#58A6FF">Voice</text>
    <text x="75" y="164" font-size="16" fill="#F0F6FC">STT / TTS</text>
    <text x="75" y="194" font-size="14" fill="#8B949E">ElevenLabs</text>
    <text x="75" y="218" font-size="14" fill="#8B949E">wake word flows</text>
    <text x="75" y="242" font-size="14" fill="#8B949E">speech interfaces</text>
  </g>
  <g>
    <rect x="268" y="100" width="190" height="190" rx="18" fill="#161B22" stroke="#30363D"/>
    <text x="288" y="132" font-size="18" font-weight="700" fill="#A371F7">Retrieve</text>
    <text x="288" y="164" font-size="16" fill="#F0F6FC">RAG / Search</text>
    <text x="288" y="194" font-size="14" fill="#8B949E">Elasticsearch</text>
    <text x="288" y="218" font-size="14" fill="#8B949E">BM25 + vectors</text>
    <text x="288" y="242" font-size="14" fill="#8B949E">RRF / reranking</text>
  </g>
  <g>
    <rect x="481" y="100" width="190" height="190" rx="18" fill="#161B22" stroke="#30363D"/>
    <text x="501" y="132" font-size="18" font-weight="700" fill="#3FB950">Models</text>
    <text x="501" y="164" font-size="16" fill="#F0F6FC">LLM / local AI</text>
    <text x="501" y="194" font-size="14" fill="#8B949E">OpenAI</text>
    <text x="501" y="218" font-size="14" fill="#8B949E">Ollama / Qwen</text>
    <text x="501" y="242" font-size="14" fill="#8B949E">grounding checks</text>
  </g>
  <g>
    <rect x="694" y="100" width="150" height="190" rx="18" fill="#161B22" stroke="#30363D"/>
    <text x="714" y="132" font-size="18" font-weight="700" fill="#58A6FF">APIs</text>
    <text x="714" y="164" font-size="16" fill="#F0F6FC">FastAPI</text>
    <text x="714" y="194" font-size="14" fill="#8B949E">Express</text>
    <text x="714" y="218" font-size="14" fill="#8B949E">REST contracts</text>
  </g>
  <g>
    <rect x="867" y="100" width="178" height="190" rx="18" fill="#161B22" stroke="#30363D"/>
    <text x="887" y="132" font-size="18" font-weight="700" fill="#F0F6FC">Product</text>
    <text x="887" y="164" font-size="16" fill="#F0F6FC">Next.js / React</text>
    <text x="887" y="194" font-size="14" fill="#8B949E">Firebase</text>
    <text x="887" y="218" font-size="14" fill="#8B949E">MongoDB</text>
    <text x="887" y="242" font-size="14" fill="#8B949E">Docker / CI</text>
  </g>
</g>
</svg>''',
    )


def initial_stats() -> None:
    write(
        GENERATED / "github-stats.svg",
        '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 170" role="img" aria-labelledby="title desc">
<title id="title">GitHub snapshot</title>
<desc id="desc">Initial generated snapshot pending GitHub Actions refresh.</desc>
<rect width="980" height="170" rx="22" fill="#0D1117"/>
<rect x="20" y="20" width="940" height="130" rx="16" fill="#161B22" stroke="#30363D"/>
<text x="50" y="65" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="22" font-weight="700" fill="#F0F6FC">GitHub snapshot</text>
<text x="50" y="100" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="16" fill="#8B949E">Run scripts/update_profile.py or the Update Profile workflow to refresh public repository counts and stars.</text>
<text x="50" y="126" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="14" fill="#58A6FF">Source: GitHub public repository metadata • no fabricated statistics</text>
</svg>''',
    )


if __name__ == "__main__":
    banner()
    architecture()
    ai_stack()
    initial_stats()
    print("Generated profile SVG assets.")
