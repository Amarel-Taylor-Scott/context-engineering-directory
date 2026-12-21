"""Context Engineering Directory - curated registry.

A catalog of tools for **building, measuring, and optimizing the context you feed
an LLM** - token counting/tokenization, turning repos & files into context,
constructing/composing prompts within a budget, and compressing context.

This is the *context-engineering* catalog (what goes into the window) - distinct
from prompt evaluation / observability, RAG frameworks, and fine-tuning. Each
entry records: name, org, category, whether it is open source, its license, a
short note, and a canonical link. Curated for accuracy - uncertain licenses/URLs
are omitted.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    token_tooling = "token_tooling"
    repo_to_context = "repo_to_context"
    prompt_construction = "prompt_construction"
    context_compression = "context_compression"

    @property
    def label(self) -> str:
        return {
            "token_tooling": "Token Counting & Tokenization",
            "repo_to_context": "Repo / Files → Context",
            "prompt_construction": "Prompt & Context Construction",
            "context_compression": "Context & Prompt Compression",
        }[self.value]


@dataclass(frozen=True)
class Tool:
    name: str
    org: str
    category: Category
    url: str               # GitHub repo
    open_source: bool
    license: str           # SPDX-ish id, or "Proprietary"
    note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry - curated context-engineering tools and platforms (links only).
# Licenses verified to best effort; uncertain ones omitted.
# ---------------------------------------------------------------------------
TOOLS: list[Tool] = [
    # --- Token counting & tokenization ---
    Tool("tiktoken", "OpenAI", Category.token_tooling,
         "https://github.com/openai/tiktoken", True, "MIT",
         note="Fast BPE tokenizer for counting tokens for OpenAI models.",
         tags=("tokens", "bpe", "popular")),
    Tool("Hugging Face Tokenizers", "Hugging Face", Category.token_tooling,
         "https://github.com/huggingface/tokenizers", True, "Apache-2.0",
         note="Fast (Rust) tokenizers used across Hugging Face models.",
         tags=("tokenizer", "rust")),
    Tool("SentencePiece", "Google", Category.token_tooling,
         "https://github.com/google/sentencepiece", True, "Apache-2.0",
         note="Unsupervised text tokenizer/detokenizer used by many LLMs.",
         tags=("tokenizer", "subword")),
    Tool("ttok", "Simon Willison", Category.token_tooling,
         "https://github.com/simonw/ttok", True, "Apache-2.0",
         note="CLI to count and truncate text to a token budget (tiktoken-based).",
         tags=("cli", "tokens")),
    Tool("tokencost", "AgentOps", Category.token_tooling,
         "https://github.com/AgentOps-AI/tokencost", True, "MIT",
         note="Estimate token counts and USD cost across many model APIs.",
         tags=("cost", "tokens")),

    # --- Repo / files → context ---
    Tool("Repomix", "yamadashy", Category.repo_to_context,
         "https://github.com/yamadashy/repomix", True, "MIT",
         note="Pack an entire repository into a single AI-friendly file.",
         tags=("repo", "packing", "popular")),
    Tool("code2prompt", "mufeedvh", Category.repo_to_context,
         "https://github.com/mufeedvh/code2prompt", True, "MIT",
         note="Turn a codebase into a structured LLM prompt (CLI).",
         tags=("repo", "cli")),
    Tool("gitingest", "cyclotruc", Category.repo_to_context,
         "https://github.com/cyclotruc/gitingest", True, "MIT",
         note="Turn any Git repository into prompt-friendly text.",
         tags=("repo", "ingest")),
    Tool("files-to-prompt", "Simon Willison", Category.repo_to_context,
         "https://github.com/simonw/files-to-prompt", True, "Apache-2.0",
         note="Concatenate a directory of files into a single prompt.",
         tags=("files", "cli")),

    # --- Prompt & context construction ---
    Tool("Priompt", "Anysphere", Category.prompt_construction,
         "https://github.com/anysphere/priompt", True, "MIT",
         note="Priority-based prompt/context construction (JSX-like token budgets).",
         tags=("priority", "budget")),
    Tool("org-brain-generator", "Teleion Labs", Category.prompt_construction,
         "https://github.com/Amarel-Taylor-Scott/org-brain-generator", True, "MIT",
         note="Pure-stdlib composable Analog 0-100 Epistemic Org Brain and Context Pack generator with 37+ CLI subcommands, bidirectional Markdown/Obsidian vault sync, and STDIO + HTTP /mcp/v1 MCP server.",
         tags=("org-brain", "context-packs", "epistemic", "obsidian", "mcp")),
    Tool("Teleion Labs Analog Org Brain & Policy Contradiction Shield", "Teleion Labs", Category.prompt_construction,
         "https://teleionlabs.com", False, "Proprietary",
         note="Hosted Analog 0-100 Epistemic Org Brain and Policy Contradiction Shield scoring Confidence, Signal Strength, and Contention across assembled context signals.",
         tags=("hosted", "org-brain", "contradiction-shield", "epistemic", "context")),

    # --- Context & prompt compression ---
    Tool("LLMLingua", "Microsoft", Category.context_compression,
         "https://github.com/microsoft/LLMLingua", True, "MIT",
         note="Compress prompts to cut tokens while preserving meaning.",
         tags=("compression", "tokens")),
]
