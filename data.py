"""AI Browser Agents Directory — curated registry.

A catalog of tools and products that let an AI agent **drive a web browser** to
complete tasks: open-source browser-agent frameworks, headless-browser
infrastructure built for agents, and the consumer/enterprise products that
browse and act on the web for you.

Each entry records: name, org, category, whether it is open source, its license
(or "Proprietary"), a short note, and a canonical link (GitHub repo for OSS,
homepage for hosted services/products). This is a smaller, fast-moving space —
curation favors accuracy over count, and uncertain licenses/entries are omitted
rather than guessed.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    agent_framework = "agent_framework"
    browser_testing = "browser_testing"
    headless_infra = "headless_infra"
    consumer_agent = "consumer_agent"

    @property
    def label(self) -> str:
        return {
            "agent_framework": "Open-Source Browser-Agent Frameworks & Tools",
            "browser_testing": "Browser Testing Agents & Tools",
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
# Registry — curated, public browser-agent tools/products (links only).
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

    # --- Browser testing agents & tools ---
    Tool("Agent QA", "Vostride", Category.browser_testing,
         "https://github.com/vostride/agent-qa", False, "FSL-1.1-ALv2",
         note="Runs natural-language web and mobile application tests with execution memory.",
         tags=("testing", "mcp", "cli", "mobile")),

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
