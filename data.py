"""AI Browser Agents Directory - curated registry.

A catalog of tools and products that let an AI agent **drive a web browser** to
complete tasks: open-source browser-agent frameworks, headless-browser
infrastructure built for agents, and the consumer/enterprise products that
browse and act on the web for you.

Each entry records: name, org, category, whether it is open source, its license
(or "Proprietary"), a short note, and a canonical link (GitHub repo for OSS,
homepage for hosted services/products). This is a smaller, fast-moving space;
curation favors accuracy over count, and uncertain licenses/entries are omitted
rather than guessed.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    agent_framework = "agent_framework"
    headless_infra = "headless_infra"
    consumer_agent = "consumer_agent"

    @property
    def label(self) -> str:
        return {
            "agent_framework": "Open-Source Browser-Agent Frameworks & Tools",
            "headless_infra": "Headless Browser Infrastructure (for agents)",
            "consumer_agent": "Consumer & Enterprise Browser Agents (products)",
        }[self.value]


@dataclass(frozen=True)
class Tool:
    name: str
    org: str
    category: Category
    url: str               # GitHub repo for OSS, homepage for hosted services
    open_source: bool
    license: str           # SPDX-ish id, or "Proprietary"
    note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry - curated, public browser-agent tools/products (links only).
# Licenses verified to best effort; uncertain ones omitted. Steel/Browserless
# are listed as their commercial hosted products (their OSS terms vary/changed).
# ---------------------------------------------------------------------------
TOOLS: list[Tool] = [
    # --- Open-source browser-agent frameworks & tools ---
    Tool("browser-use", "browser-use", Category.agent_framework,
         "https://github.com/browser-use/browser-use", True, "MIT",
         note="Let LLMs control a real browser to complete tasks (Python).",
         tags=("python", "llm", "popular")),
    Tool("Stagehand", "Browserbase", Category.agent_framework,
         "https://github.com/browserbase/stagehand", True, "MIT",
         note="AI browser automation framework for TS/Node (act/extract/observe).",
         tags=("typescript", "automation")),
    Tool("Skyvern", "Skyvern AI", Category.agent_framework,
         "https://github.com/Skyvern-AI/skyvern", True, "AGPL-3.0",
         note="Automate browser workflows with LLMs + computer vision.",
         tags=("workflows", "vision")),
    Tool("LaVague", "LaVague", Category.agent_framework,
         "https://github.com/lavague-ai/LaVague", True, "Apache-2.0",
         note="Framework for building large-action-model web agents.",
         tags=("python", "lam")),
    Tool("Self-Operating Computer", "OthersideAI", Category.agent_framework,
         "https://github.com/OthersideAI/self-operating-computer", True, "MIT",
         note="Multimodal agent that operates the computer/browser via screenshots.",
         tags=("multimodal", "computer-use")),
    Tool("Playwright MCP", "Microsoft", Category.agent_framework,
         "https://github.com/microsoft/playwright-mcp", True, "Apache-2.0",
         note="MCP server giving agents structured browser control via Playwright.",
         tags=("mcp", "playwright")),
    Tool("browser-autopilot", "Amarel-Taylor-Scott", Category.agent_framework,
         "https://github.com/Amarel-Taylor-Scott/browser-autopilot", True, "MIT",
         note="Declarative LLM browser-automation agent with self-troubleshooting failure diagnosis, step auto-healing, and session recording.",
         tags=("python", "playwright", "auto-healing", "automation")),
    Tool("UI-TARS Desktop", "ByteDance", Category.agent_framework,
         "https://github.com/bytedance/UI-TARS-desktop", True, "Apache-2.0",
         note="Open-source multimodal GUI and computer-use desktop agent stack powered by UI-TARS vision-language models.",
         tags=("computer-use", "desktop", "multimodal", "gui-agent")),
    Tool("Cua (Computer-Use Agents)", "Cua", Category.agent_framework,
         "https://github.com/trycua/cua", True, "MIT",
         note="Open-source Computer-Use drivers, cross-OS macOS/Linux/Windows VM sandboxes, and evaluation benchmarks.",
         tags=("computer-use", "sandbox", "vm", "desktop")),
    Tool("Freefall", "walidboulanouar", Category.agent_framework,
         "https://github.com/walidboulanouar/freefall", True, "MIT",
         note="Open-source voice and screen computer-use agent for macOS that clicks and drives apps via natural speech.",
         tags=("computer-use", "macos", "voice", "screen-agent")),
    Tool("OpenCLI", "jackwener", Category.agent_framework,
         "https://github.com/jackwener/OpenCLI", True, "Apache-2.0",
         note="Turn websites into CLI commands and automate a logged-in Chrome browser for Claude Code, Cursor, and MCP agents.",
         tags=("chrome", "cli", "mcp", "logged-in-browser")),
    Tool("OpenMausBot", "milind-soni", Category.agent_framework,
         "https://github.com/milind-soni/OpenMausBot", True, "Apache-2.0",
         note="Open-source virtual-machine desktop and browser computer-use agent harness.",
         tags=("computer-use", "vm", "desktop", "autonomous")),
    Tool("Page Agent", "Alibaba", Category.agent_framework,
         "https://github.com/alibaba/page-agent", True, "MIT",
         note="In-page JavaScript GUI agent that controls web interfaces directly with natural-language instructions.",
         tags=("javascript", "in-page", "gui-agent", "dom")),
    Tool("agent-desktop", "Vercel Labs", Category.agent_framework,
         "https://github.com/vercel-labs/agent-desktop", True, "Apache-2.0",
         note="Cross-platform computer-use CLI for AI agents operating macOS, Windows, and Linux apps via the OS accessibility tree.",
         tags=("computer-use", "cli", "accessibility-tree", "desktop")),
    Tool("OmniParser", "Microsoft", Category.agent_framework,
         "https://github.com/microsoft/OmniParser", True, "CC-BY-4.0",
         note="Vision-based screen parsing and Set-of-Mark UI element grounding toolkit for GUI agents.",
         tags=("screen-parsing", "vision", "som", "gui-agent")),
    Tool("browser-harness", "browser-use", Category.agent_framework,
         "https://github.com/browser-use/browser-harness", True, "MIT",
         note="Lightweight harness letting coding agents (Claude Code, Codex, Cursor) operate a user's real logged-in Chrome profile.",
         tags=("chrome", "logged-in-browser", "harness", "agents")),
    Tool("Nanobrowser", "Nanobrowser", Category.agent_framework,
         "https://github.com/nanobrowser/nanobrowser", True, "Apache-2.0",
         note="Open-source Chrome extension running multi-agent web workflows inside your logged-in browser.",
         tags=("chrome-extension", "multi-agent", "logged-in-browser")),
    Tool("Agent S", "Simular AI", Category.agent_framework,
         "https://github.com/simular-ai/Agent-S", True, "Apache-2.0",
         note="Open-source agentic framework for autonomous desktop and browser computer-use tasks.",
         tags=("computer-use", "desktop", "python", "gui-agent")),
    Tool("Windows-MCP", "CursorTouch", Category.agent_framework,
         "https://github.com/CursorTouch/Windows-MCP", True, "MIT",
         note="MCP server giving AI agents native Windows desktop computer-use control via UI Automation accessibility trees.",
         tags=("mcp", "windows", "computer-use", "accessibility-tree")),
    Tool("BrowserSkill", "Tencent", Category.agent_framework,
         "https://github.com/Tencent/BrowserSkill", True, "MIT",
         note="CLI and browser extension letting AI agents share a real logged-in browser without interrupting active user work.",
         tags=("logged-in-browser", "cli", "extension", "skill.md")),
    Tool("Bytebot", "Bytebot AI", Category.agent_framework,
         "https://github.com/bytebot-ai/bytebot", True, "Apache-2.0",
         note="Self-hosted containerized Linux desktop agent that automates browser and desktop apps via natural language.",
         tags=("computer-use", "self-hosted", "desktop", "container")),
    Tool("Magentic-UI", "Microsoft", Category.agent_framework,
         "https://github.com/microsoft/magentic-ui", True, "MIT",
         note="Human-centered web and local filesystem co-planning agent with action guards and live browser supervision.",
         tags=("human-in-the-loop", "browser", "filesystem", "co-planning")),
    Tool("Screenpipe", "Screenpipe", Category.agent_framework,
         "https://github.com/mediar-ai/screenpipe", False, "Source-available (Screenpipe Commercial License)",
         note="Continuous local screen OCR and audio desktop memory engine with MCP integration (free personal/research use; commercial license for teams).",
         tags=("computer-use", "screen-capture", "ocr", "local-memory")),
    Tool("org-brain-generator", "Teleion Labs", Category.agent_framework,
         "https://github.com/Amarel-Taylor-Scott/org-brain-generator", True, "MIT",
         note="v0.9.0 pure-stdlib Computer-Use Set-of-Mark & Startup-to-Finish RFC 8785 JCS Journey Engine + Multi-Silo 0-100% Analog Org Brain calibrated at 70% (70/100) Default Usable Confidence.",
         tags=("computer-use", "org-brain", "som", "jcs", "analog-confidence")),

    # --- Headless browser infrastructure (for agents) ---
    Tool("Browserbase", "Browserbase", Category.headless_infra,
         "https://www.browserbase.com", False, "Proprietary",
         note="Managed headless browsers built for AI agents at scale.",
         tags=("managed", "scale", "popular")),
    Tool("Steel", "Steel", Category.headless_infra,
         "https://steel.dev", False, "Proprietary",
         note="Browser API/infrastructure purpose-built for AI agents.",
         tags=("browser-api", "infra")),
    Tool("Browserless", "Browserless", Category.headless_infra,
         "https://www.browserless.io", False, "Proprietary",
         note="Hosted headless-Chrome service for automation and agents.",
         tags=("headless-chrome", "hosted")),

    # --- Consumer & enterprise browser agents (products) ---
    Tool("ChatGPT Agent (Operator)", "OpenAI", Category.consumer_agent,
         "https://chatgpt.com", False, "Proprietary",
         note="Agent mode (incl. Operator) that browses and completes web tasks.",
         tags=("product", "agent-mode")),
    Tool("Claude (Computer Use)", "Anthropic", Category.consumer_agent,
         "https://www.anthropic.com", False, "Proprietary",
         note="Computer-use API + Claude for Chrome to control a browser.",
         tags=("product", "computer-use")),
    Tool("Project Mariner", "Google", Category.consumer_agent,
         "https://deepmind.google", False, "Proprietary",
         note="Gemini-based research agent that navigates the web (limited preview).",
         tags=("product", "gemini")),
    Tool("Copilot Actions", "Microsoft", Category.consumer_agent,
         "https://copilot.microsoft.com", False, "Proprietary",
         note="Copilot can browse and take actions on the web on your behalf.",
         tags=("product", "copilot")),
    Tool("Manus", "Manus", Category.consumer_agent,
         "https://manus.im", False, "Proprietary",
         note="General autonomous agent that operates a browser to complete tasks.",
         tags=("product", "autonomous")),
]
