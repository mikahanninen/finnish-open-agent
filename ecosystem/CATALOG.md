# 🇫🇮 Finnish Open Agent — Directory

> Auto-generated from [`registry.yaml`](./registry.yaml) by `scripts/render_catalog.py`. **Do not edit by hand.**

A curated, link-only directory of open AI components — models, frameworks, MCP servers, skills and tools — with Finnish services and the Finnish language as sections of their own. Every project below is owned by its author and used under its own license — we link, we don't copy. To add yours, see [CONTRIBUTING.md](../CONTRIBUTING.md).

**87 entries** (14 Finnish) in 12 categories. Badges: `MCP` · `Skill` · `Agent` · `Library` · `Framework` · `Model` · `Tool` · `Spec` · `🇫🇮` Finnish service or language.

## Finnish services & data

MCP servers, CLIs and skills that connect agents to Finnish services and open data.

### [Finnish Open Data (CLI skill)](https://github.com/mikahanninen/finnish-open-agent/tree/main/skills/finnish-open-data) `Skill` `🇫🇮`

A copy-pasteable curl/jq playbook for the same Finnish open APIs, for use when no MCP server is connected.

**Author:** Finnish Open Agent · _first-party_ · **License:** MIT · **Lang:** Markdown · **Tags:** curl, cli, open-data · **Checked:** 2026-12-13

### [Finnish Services MCP](https://github.com/mikahanninen/finnish-open-agent/tree/main/src/finnish_open_agent) `MCP` `🇫🇮`

Open-source, portable, agent-friendly toolkit exposing Finnish open data as 40 tools — usable as a CLI (human), JSON (AI), or MCP server. Covers electricity prices, FMI weather/air-quality/sea/radiation, Digitraffic road/rail/marine + Digitransit routing, PRH/YTJ, avoindata.fi, Statistics Finland & Suomi.fi services, Eduskunta MPs & votes, Finna culture, NLS geocoding, libraries, THL health statistics, and events.

**Author:** Finnish Open Agent · _first-party_ · **License:** MIT · **Lang:** Python · **Tags:** digitraffic, fmi, prh, statistics-finland, eduskunta, finna, thl, cli · **Checked:** 2026-12-13

### [digitraffic-mcp](https://github.com/cao-jacky/digitraffic-mcp) `MCP` `🇫🇮`

A read-only MCP server for Fintraffic's Digitraffic open data: road weather stations and forecasts, weather cameras, traffic measurement stations and traffic messages. No API key needed.

**Author:** cao-jacky · **License:** MIT · **Lang:** Python · **Tags:** digitraffic, fintraffic, road-weather, weather-cameras · **Checked:** 2026-12-13

### [fi-eli-mcp](https://github.com/matematicsolutions/fi-eli-mcp) `MCP` `🇫🇮`

MCP server for the Finlex open-data API. Fetches consolidated statutes with ELI identifiers and verifiable citations; installs with one uvx command.

**Author:** matematicsolutions · **License:** Apache-2.0 · **Lang:** Python · **Tags:** finlex, law, eli, citations · **Checked:** 2026-12-13

### [finland-law-mcp-server](https://github.com/cyanheads/finland-law-mcp-server) `MCP` `🇫🇮`

Search and read Finnish statutes, court decisions and government proposals from Finlex, resolve citations and trace amendments. Runs over STDIO or Streamable HTTP.

**Author:** cyanheads · **License:** Apache-2.0 · **Lang:** TypeScript · **Tags:** finlex, law, statutes, case-law · **Checked:** 2026-12-13

### [finland-traffic-mcp](https://github.com/krathina/finland-traffic-mcp) `MCP` `🇫🇮`

MCP server for live Finnish road traffic. It compares the realistic routes for a trip against Fintraffic Digitraffic data: traffic speeds, incidents, roadworks and road weather. Works without an API key; the author marks it as early-stage.

**Author:** krathina · **License:** MIT · **Lang:** TypeScript · **Tags:** digitraffic, fintraffic, road, traffic, routes · **Checked:** 2026-12-13

### [maiklubi](https://github.com/jannemakela/maiklubi) `Skill` `Library` `🇫🇮`

An AI-friendly CLI for myclub.fi that consolidates family sports-club management — events, RSVPs, invoices, and notifications across multiple members and clubs — from the terminal or an AI agent. Every command supports --json output and the repo ships a bundled agent skill.

**Author:** Janne Mäkelä · **License:** MIT · **Lang:** TypeScript · **Site:** https://maiklubi.com/ · **Tags:** myclub, sports-club, cli, agent-skill, json · **Checked:** 2026-12-13

### [WilmAI](https://github.com/aikarjal/wilmai) `Library` `🇫🇮`

An independent, open-source CLI that reads Finland's Wilma school system — schedules, homework, exams, grades, attendance, messages, and news — as consistent JSON across tenants. Ships an interactive parent dashboard plus a non-interactive command mode designed for AI-agent integration. Unaffiliated with Visma.

**Author:** aikarjal · **License:** MIT · **Lang:** TypeScript · **Site:** https://www.wilm.ai/ · **Tags:** wilma, school, cli, agent-friendly, json · **Checked:** 2026-12-13

## Finnish language

Models and language tools built for Finnish.

### [Ahma](https://huggingface.co/Finnish-NLP) `Model` `🇫🇮`

Small Finnish language models from the Finnish-NLP community: Ahma 3B and 7B, and the newer Ahma 2 4B Instruct. Apache 2.0 and small enough to try on your own machine.

**Author:** Finnish-NLP · **License:** Apache-2.0 · **Tags:** llm, finnish, small-model · **Checked:** 2026-12-13

### [Finnish ModernBERT](https://huggingface.co/TurkuNLP/finnish-modernbert-base) `Model` `🇫🇮`

Encoder models for Finnish in tiny, base and large sizes from the University of Turku. A starting point for classification and retrieval when a full LLM is more than the task needs.

**Author:** TurkuNLP · **License:** Apache-2.0 · **Tags:** encoder, classification, retrieval, finnish · **Checked:** 2026-12-13

### [Poro 2](https://huggingface.co/LumiOpen) `Model` `🇫🇮`

Open-weight LLM family tuned for Finnish: 8B and 70B models built on Llama and trained on the LUMI supercomputer, plus an 8B variant with a long context window. The licence is Meta's Llama licence, not an OSI one, so read the terms before commercial use.

**Author:** AMD Silo AI & TurkuNLP · **License:** Llama 3.3 Community License · **Tags:** llm, finnish, lumi, llama · **Checked:** 2026-12-13

### [Voikko](https://github.com/voikko/corevoikko) `Library` `🇫🇮`

The long-standing open-source library for Finnish morphology, spell checking and hyphenation (libvoikko with the voikko-fi language data). Useful as a deterministic check next to a language model.

**Author:** Voikko project · **License:** MPL 1.1 / GPL 2+ / LGPL 2.1+ · **Lang:** C++ · **Tags:** morphology, spellcheck, hyphenation, finnish · **Checked:** 2026-12-13

## Open models

Open-weight model families you can download and run yourself.

### [EuroLLM](https://huggingface.co/utter-project) `Model`

Multilingual LLM family built in Europe for European languages, in 1.7B, 9B and 22B sizes under Apache 2.0.

🇫🇮 Finnish is listed among the supported languages on the model card.

**Author:** UTTER project · **License:** Apache-2.0 · **Tags:** llm, multilingual, european · **Checked:** 2026-12-13

### [Gemma](https://huggingface.co/google/gemma-4-12B-it) `Model`

Google's open-weight model family. The Gemma 4 generation runs from small edge models to a 31B model and is released under Apache 2.0.

**Author:** Google · **License:** Apache-2.0 · **Tags:** llm, local, multimodal · **Checked:** 2026-12-13

### [gpt-oss](https://huggingface.co/openai/gpt-oss-20b) `Model`

OpenAI's open-weight model line under Apache 2.0. The 20B model is the one sized for local use.

**Author:** OpenAI · **License:** Apache-2.0 · **Tags:** llm, reasoning, local · **Checked:** 2026-12-13

### [Mistral open models](https://huggingface.co/mistralai) `Model`

Open-weight releases from the French lab Mistral AI, including the Mistral Small and Ministral lines. Licences differ by model, so check the card of the one you pick.

**Author:** Mistral AI · **License:** Apache-2.0 for several models (check each model) · **Tags:** llm, european, local · **Checked:** 2026-12-13

### [Qwen](https://huggingface.co/Qwen) `Model`

A broad open-weight model family from Alibaba Cloud with frequent releases; the recent models checked here are Apache 2.0 and accept images as well as text.

**Author:** Alibaba Cloud · **License:** Apache-2.0 (check each model) · **Tags:** llm, multimodal, local · **Checked:** 2026-12-13

## Running models

Local and self-hosted inference, plus a gateway to put in front of it.

### [LiteLLM](https://github.com/BerriAI/litellm) `Tool`

An AI gateway and SDK that calls 100+ model APIs in one format, with cost tracking and guardrails. Lets you swap a hosted model for a local one without touching agent code.

**Author:** BerriAI · **License:** MIT (enterprise directory licensed separately) · **Lang:** Python · **Tags:** gateway, proxy, cost-tracking · **Checked:** 2026-12-13

### [llama.cpp](https://github.com/ggml-org/llama.cpp) `Tool`

LLM inference in C/C++. The engine under many local-model tools, and the most direct way to run a GGUF model on a laptop or a server.

**Author:** ggml-org · **License:** MIT · **Lang:** C++ · **Tags:** inference, local, gguf · **Checked:** 2026-12-13

### [LocalAI](https://github.com/mudler/LocalAI) `Tool`

A self-hosted engine that runs language, vision, voice and image models on your own hardware, with no GPU required.

**Author:** mudler · **License:** MIT · **Lang:** Go · **Tags:** inference, self-hosted, api · **Checked:** 2026-12-13

### [MLX LM](https://github.com/ml-explore/mlx-lm) `Tool`

Runs and fine-tunes LLMs with Apple's MLX framework. Worth a look if your development machine is an Apple silicon Mac.

**Author:** Apple (ml-explore) · **License:** MIT · **Lang:** Python · **Tags:** inference, local, apple-silicon · **Checked:** 2026-12-13

### [Ollama](https://github.com/ollama/ollama) `Tool`

Pulls and runs open models with one command and serves them over a local API. The easiest first step into local models.

**Author:** Ollama · **License:** MIT · **Lang:** Go · **Site:** https://ollama.com/ · **Tags:** inference, local, api · **Checked:** 2026-12-13

### [vLLM](https://github.com/vllm-project/vllm) `Tool`

High-throughput, memory-efficient inference and serving engine for LLMs. The usual choice when a model has to serve many users from GPUs you control.

**Author:** vLLM project · **License:** Apache-2.0 · **Lang:** Python · **Tags:** inference, serving, gpu · **Checked:** 2026-12-13

## Agent frameworks

Libraries for the agent loop, tools, state and orchestration.

### [Agent Development Kit (ADK)](https://github.com/google/adk-python) `Framework`

Google's code-first Python toolkit for building, evaluating and deploying agents.

**Author:** Google · **License:** Apache-2.0 · **Lang:** Python · **Tags:** multi-agent, evaluation, deployment · **Checked:** 2026-12-13

### [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python) `Framework`

Anthropic's Python SDK for building agents on the same agent loop, tools and permission model that Claude Code uses.

**Author:** Anthropic · **License:** MIT · **Lang:** Python · **Tags:** agent-loop, tools, python · **Checked:** 2026-12-13

### [DSPy](https://github.com/stanfordnlp/dspy) `Framework`

Programs language models with typed modules instead of hand-written prompts, then optimises the prompts against your own metric.

**Author:** Stanford NLP · **License:** MIT · **Lang:** Python · **Tags:** prompt-optimization, pipelines, python · **Checked:** 2026-12-13

### [LangGraph](https://github.com/langchain-ai/langgraph) `Framework`

Builds agents as graphs with explicit state, checkpoints and human-in-the-loop steps. Suits long-running workflows that have to survive a restart.

**Author:** LangChain · **License:** MIT · **Lang:** Python · **Tags:** orchestration, state, graph · **Checked:** 2026-12-13

### [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) `Framework`

Framework for building, orchestrating and deploying agents and multi-agent workflows in Python and .NET. The natural pick for teams already on the Microsoft stack.

**Author:** Microsoft · **License:** MIT · **Lang:** Python, .NET · **Tags:** multi-agent, workflows, dotnet · **Checked:** 2026-12-13

### [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) `Framework`

A lightweight framework for multi-agent workflows: agents, tools, handoffs and tracing in a small API.

**Author:** OpenAI · **License:** MIT · **Lang:** Python · **Tags:** multi-agent, handoffs, python · **Checked:** 2026-12-13

### [Pydantic AI](https://github.com/pydantic/pydantic-ai) `Framework`

A typed Python agent framework from the Pydantic team. Tool arguments and model outputs are validated end to end, which keeps agent code testable.

**Author:** Pydantic · **License:** MIT · **Lang:** Python · **Tags:** typed, python, structured-output · **Checked:** 2026-12-13

### [smolagents](https://github.com/huggingface/smolagents) `Framework`

A barebones library for agents that write and run code as their actions. Small enough to read in one sitting.

**Author:** Hugging Face · **License:** Apache-2.0 · **Lang:** Python · **Tags:** code-agents, minimal, python · **Checked:** 2026-12-13

## MCP & skills

The protocol, SDKs, servers and skill formats that give agents their tools.

### [Agent Skills specification](https://github.com/agentskills/agentskills) `Spec`

The specification and documentation for Agent Skills, the SKILL.md folder format this repository's own skills follow.

**Author:** Agent Skills · **License:** Apache-2.0 · **Site:** https://agentskills.io/ · **Tags:** skills, specification, skill-md · **Checked:** 2026-12-13

### [Agent2Agent (A2A) protocol](https://github.com/a2aproject/A2A) `Spec`

An open protocol for communication between agents built by different teams on different stacks. MCP connects an agent to tools; A2A connects agents to each other.

**Author:** A2A project · **License:** Apache-2.0 · **Tags:** protocol, multi-agent, interoperability · **Checked:** 2026-12-13

### [Anthropic skills](https://github.com/anthropics/skills) `Skill`

Anthropic's public skills repository. Good working examples of how to structure a skill, including the document-creation skills behind Claude's file features.

**Author:** Anthropic · **License:** Apache-2.0 for many skills (see repository) · **Lang:** Python · **Tags:** skills, examples, documents · **Checked:** 2026-12-13

### [Context7](https://github.com/upstash/context7) `MCP`

Serves up-to-date library documentation to coding agents, which cuts down on answers written against an old version of an API.

**Author:** Upstash · **License:** MIT · **Lang:** TypeScript · **Tags:** mcp, documentation, coding · **Checked:** 2026-12-13

### [FastMCP](https://github.com/PrefectHQ/fastmcp) `Library`

A fast, Pythonic way to build MCP servers and clients, with more batteries included than the official SDK.

**Author:** Prefect · **License:** Apache-2.0 · **Lang:** Python · **Tags:** mcp, sdk, python · **Checked:** 2026-12-13

### [GitHub MCP Server](https://github.com/github/github-mcp-server) `MCP`

GitHub's official MCP server: repositories, issues, pull requests and code-scanning alerts as agent tools.

**Author:** GitHub · **License:** MIT · **Lang:** Go · **Tags:** mcp, github, issues, pull-requests · **Checked:** 2026-12-13

### [MCP Inspector](https://github.com/modelcontextprotocol/inspector) `Tool`

Testing and debugging tool for MCP servers: call tools by hand and see exactly what the server returns before an agent does.

**Author:** Model Context Protocol · **License:** Apache-2.0 / MIT (project in licence transition) · **Lang:** TypeScript · **Tags:** mcp, testing, debugging · **Checked:** 2026-12-13

### [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) `Library`

The official Python SDK for MCP servers and clients. Version 2 renamed parts of the API, so pin the major version you build against.

**Author:** Model Context Protocol · **License:** MIT · **Lang:** Python · **Tags:** mcp, sdk, python · **Checked:** 2026-12-13

### [MCP reference servers](https://github.com/modelcontextprotocol/servers) `MCP`

The reference servers maintained by the MCP project. Read them first to see how a well-behaved server is put together.

**Author:** Model Context Protocol · **License:** Apache-2.0 / MIT (project in licence transition) · **Lang:** TypeScript · **Tags:** mcp, reference, servers · **Checked:** 2026-12-13

### [MCP Registry](https://github.com/modelcontextprotocol/registry) `Tool`

The community-driven registry service for MCP servers. Publish your server here so clients and other directories can find it.

**Author:** Model Context Protocol · **License:** Apache-2.0 / MIT (project in licence transition) · **Lang:** Go · **Tags:** mcp, registry, discovery · **Checked:** 2026-12-13

### [skills CLI](https://github.com/vercel-labs/skills) `Tool`

The npx skills installer. One command adds a skill from any GitHub repository to your agent; this repository's skills install with it.

**Author:** Vercel Labs · **License:** MIT · **Lang:** TypeScript · **Tags:** skills, installer, npx · **Checked:** 2026-12-13

## Ready-made agents

Open-source agents you can install and use as they are, or take apart.

### [Cline](https://github.com/cline/cline) `Agent`

An autonomous coding agent available as an IDE extension, a CLI and an SDK.

**Author:** Cline · **License:** Apache-2.0 · **Tags:** coding-agent, ide, cli · **Checked:** 2026-12-13

### [Codex CLI](https://github.com/openai/codex) `Agent`

OpenAI's coding agent for the terminal, open source under Apache 2.0.

**Author:** OpenAI · **License:** Apache-2.0 · **Tags:** coding-agent, terminal · **Checked:** 2026-12-13

### [Gemini CLI](https://github.com/google-gemini/gemini-cli) `Agent`

Google's open-source terminal agent for Gemini models.

**Author:** Google · **License:** Apache-2.0 · **Tags:** coding-agent, terminal · **Checked:** 2026-12-13

### [goose](https://github.com/aaif-goose/goose) `Agent`

An extensible open-source agent that installs, runs, edits and tests with any LLM, and takes its extensions as MCP servers.

**Author:** Agentic AI Foundation (originally Block) · **License:** Apache-2.0 · **Lang:** Rust · **Tags:** agent, extensible, mcp, any-model · **Checked:** 2026-12-13

### [OpenClaw](https://github.com/openclaw/openclaw) `Agent`

A self-hosted personal agent that runs on your own machine and takes requests from chat apps. It acts with your permissions, so decide what it may touch before you connect it.

**Author:** OpenClaw · **License:** MIT · **Tags:** personal-assistant, messaging, self-hosted · **Checked:** 2026-12-13

### [OpenCode](https://github.com/anomalyco/opencode) `Agent`

An open-source coding agent for the terminal that works with hosted and local models alike.

**Author:** Anomaly · **License:** MIT · **Tags:** coding-agent, terminal, any-model · **Checked:** 2026-12-13

### [OpenHands](https://github.com/OpenHands/OpenHands) `Agent`

An open platform for AI-driven software development: agents that work through coding tasks on their own in a sandbox.

**Author:** OpenHands · **License:** MIT · **Tags:** coding-agent, autonomous, sandbox · **Checked:** 2026-12-13

### [pi](https://github.com/earendil-works/pi) `Agent` `Library`

An agent toolkit with a unified LLM API, an agent loop, a terminal UI and a coding-agent CLI. Small and readable, so it is a good base for building your own.

**Author:** Earendil Works · **License:** MIT · **Lang:** TypeScript · **Tags:** coding-agent, toolkit, tui · **Checked:** 2026-12-13

## Browser & automation

Ways for an agent to drive a browser, a desktop or a business process.

### [Browser Use](https://github.com/browser-use/browser-use) `Library`

A Python library that lets an LLM agent operate a browser to complete a task described in plain language.

**Author:** Browser Use · **License:** MIT · **Lang:** Python · **Tags:** browser, agent, python · **Checked:** 2026-12-13

### [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) `MCP`

Chrome DevTools for coding agents: console messages, network requests and performance traces from a live Chrome.

**Author:** Chrome DevTools · **License:** Apache-2.0 · **Lang:** TypeScript · **Tags:** browser, mcp, debugging, performance · **Checked:** 2026-12-13

### [Cua](https://github.com/trycua/cua) `Library`

Open-source drivers, sandboxes and benchmarks for computer-use agents that operate a whole desktop across operating systems.

**Author:** Cua · **License:** MIT · **Tags:** computer-use, desktop, sandbox · **Checked:** 2026-12-13

### [Page Agent](https://github.com/alibaba/page-agent) `Library`

A JavaScript GUI agent that lives inside the web page itself and controls the interface from natural-language instructions.

**Author:** Alibaba · **License:** MIT · **Lang:** TypeScript · **Tags:** browser, in-page, javascript · **Checked:** 2026-12-13

### [Playwright MCP](https://github.com/microsoft/playwright-mcp) `MCP`

Microsoft's MCP server for Playwright. The agent drives a real browser through the page's accessibility tree instead of screenshots.

**Author:** Microsoft · **License:** Apache-2.0 · **Lang:** TypeScript · **Tags:** browser, mcp, testing · **Checked:** 2026-12-13

### [Robot Framework](https://github.com/robotframework/robotframework) `Framework`

A generic, keyword-driven automation framework for acceptance testing and RPA. Deterministic scripts make a dependable counterpart to an agent, which can write them once and rerun them cheaply.

🇫🇮 Born in Finland, and the community here is large.

**Author:** Robot Framework Foundation · **License:** Apache-2.0 · **Lang:** Python · **Site:** https://robotframework.org/ · **Tags:** automation, testing, rpa, keywords · **Checked:** 2026-12-13

### [RPA Framework](https://github.com/robocorp/rpaframework) `Library`

Open-source libraries for robotic process automation, usable from both Robot Framework and Python: browsers, desktop apps, email, Excel, PDF and more.

**Author:** Robocorp · **License:** Apache-2.0 · **Lang:** Python · **Tags:** rpa, automation, python, robot-framework · **Checked:** 2026-12-13

### [Stagehand](https://github.com/browserbase/stagehand) `Library`

An SDK for extracting data from and interacting with websites that mixes natural-language steps with ordinary code.

**Author:** Browserbase · **License:** MIT · **Lang:** TypeScript · **Tags:** browser, extraction, typescript · **Checked:** 2026-12-13

### [Vibium](https://github.com/VibiumDev/vibium) `Tool`

Browser automation built as a verification layer for coding agents, so an agent can check its own work in a real browser.

**Author:** Vibium · **License:** Apache-2.0 · **Tags:** browser, verification, coding-agents · **Checked:** 2026-12-13

## Documents, search & memory

Document parsing, OCR, embeddings, vector stores and agent memory.

### [BGE-M3](https://huggingface.co/BAAI/bge-m3) `Model`

A widely used multilingual embedding model for retrieval, released under MIT. Test it on your own Finnish material before you commit to it.

**Author:** BAAI · **License:** MIT · **Tags:** embeddings, multilingual, retrieval · **Checked:** 2026-12-13

### [Docling](https://github.com/docling-project/docling) `Library`

Converts PDFs and office documents into structured output that keeps layout, tables and reading order. A strong first step for any document pipeline.

**Author:** Docling project · **License:** MIT · **Lang:** Python · **Tags:** documents, pdf, parsing · **Checked:** 2026-12-13

### [Graphiti](https://github.com/getzep/graphiti) `Library`

Builds a knowledge graph that updates in real time as an agent learns new facts. One way to give an agent memory that lasts beyond a single conversation.

**Author:** Zep · **License:** Apache-2.0 · **Lang:** Python · **Tags:** memory, knowledge-graph, agents · **Checked:** 2026-12-13

### [LanceDB](https://github.com/lancedb/lancedb) `Library`

An embedded retrieval library that runs inside your application with no server to operate. Handy for local agents and prototypes.

**Author:** LanceDB · **License:** Apache-2.0 · **Tags:** vector-search, embedded, multimodal · **Checked:** 2026-12-13

### [MarkItDown](https://github.com/microsoft/markitdown) `Tool`

A Python tool that converts files and office documents to Markdown. Lighter than a full parser when you only need text a model can read.

**Author:** Microsoft · **License:** MIT · **Lang:** Python · **Tags:** documents, markdown, conversion · **Checked:** 2026-12-13

### [Multilingual E5](https://huggingface.co/intfloat/multilingual-e5-large) `Model`

A multilingual text-embedding model under MIT covering about a hundred languages.

🇫🇮 Finnish is in the model card's language list.

**Author:** intfloat · **License:** MIT · **Tags:** embeddings, multilingual, retrieval · **Checked:** 2026-12-13

### [pgvector](https://github.com/pgvector/pgvector) `Tool`

Vector similarity search inside Postgres. If your data already lives in Postgres, start here before adding another database.

**Author:** pgvector · **License:** PostgreSQL License · **Lang:** C · **Tags:** vector-search, postgres · **Checked:** 2026-12-13

### [Qdrant](https://github.com/qdrant/qdrant) `Tool`

A vector database and search engine you can self-host. A sensible default when retrieval grows beyond a single machine.

**Author:** Qdrant · **License:** Apache-2.0 · **Lang:** Rust · **Tags:** vector-database, search, self-hosted · **Checked:** 2026-12-13

### [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) `Tool`

The classic open-source OCR engine. It runs anywhere, needs no GPU and is easy to audit.

🇫🇮 Trained Finnish language data (fin) is available in tessdata.

**Author:** Tesseract OCR · **License:** Apache-2.0 · **Lang:** C++ · **Tags:** ocr, scanned-documents · **Checked:** 2026-12-13

## Speech & voice

Speech recognition, speech synthesis and voice-agent frameworks.

### [Chatterbox Finnish](https://huggingface.co/Finnish-NLP/Chatterbox-Finnish) `Model` `🇫🇮`

A Finnish fine-tune of Resemble AI's Chatterbox text-to-speech model, under MIT.

**Author:** Finnish-NLP · **License:** MIT · **Tags:** text-to-speech, finnish, fine-tune · **Checked:** 2026-12-13

### [Whisper Large Finnish v3](https://huggingface.co/Finnish-NLP/whisper-large-finnish-v3) `Model` `🇫🇮`

Whisper large v3 fine-tuned for Finnish speech recognition by the Finnish-NLP community. Last updated in 2024, so compare it with the current base model on your own audio.

**Author:** Finnish-NLP · **License:** Apache-2.0 · **Tags:** speech-recognition, finnish, fine-tune · **Checked:** 2026-12-13

### [faster-whisper](https://github.com/SYSTRAN/faster-whisper) `Library`

A reimplementation of Whisper transcription on CTranslate2. Runs the same models faster and with less memory.

**Author:** SYSTRAN · **License:** MIT · **Lang:** Python · **Tags:** speech-recognition, ctranslate2, performance · **Checked:** 2026-12-13

### [LiveKit Agents](https://github.com/livekit/agents) `Framework`

A framework for realtime voice agents built on LiveKit's WebRTC stack.

**Author:** LiveKit · **License:** Apache-2.0 · **Lang:** Python · **Tags:** voice-agents, realtime, webrtc · **Checked:** 2026-12-13

### [Parakeet TDT 0.6B v3](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3) `Model`

A compact speech-recognition model from NVIDIA covering 25 European languages.

🇫🇮 Finnish is one of the 25 languages.

**Author:** NVIDIA · **License:** CC-BY-4.0 · **Tags:** speech-recognition, multilingual, european · **Checked:** 2026-12-13

### [Pipecat](https://github.com/pipecat-ai/pipecat) `Framework`

An open-source framework for voice agents and realtime multimodal apps. It wires speech recognition, a model and speech synthesis into one low-latency pipeline.

**Author:** Daily · **License:** BSD-2-Clause · **Lang:** Python · **Tags:** voice-agents, realtime, pipelines · **Checked:** 2026-12-13

### [Piper](https://github.com/OHF-Voice/piper1-gpl) `Tool`

A fast neural text-to-speech engine that runs fully offline. This is the maintained GPL-3.0 successor of the archived rhasspy/piper repository.

🇫🇮 A Finnish voice (fi_FI, harri) is published in piper-voices.

**Author:** Open Home Foundation · **License:** GPL-3.0 · **Tags:** text-to-speech, local, offline · **Checked:** 2026-12-13

### [Whisper](https://github.com/openai/whisper) `Model`

OpenAI's open speech-recognition model, the baseline most other speech tools build on or compare against.

🇫🇮 Finnish is one of the supported languages.

**Author:** OpenAI · **License:** MIT · **Lang:** Python · **Tags:** speech-recognition, multilingual · **Checked:** 2026-12-13

### [whisper.cpp](https://github.com/ggml-org/whisper.cpp) `Tool`

A C/C++ port of Whisper for running speech recognition on laptops, phones and small devices without Python.

**Author:** ggml-org · **License:** MIT · **Lang:** C++ · **Tags:** speech-recognition, local, edge · **Checked:** 2026-12-13

## Evals & observability

Tracing, testing and benchmarking for models and agents.

### [DeepEval](https://github.com/confident-ai/deepeval) `Framework`

An LLM evaluation framework that reads like unit tests, with ready-made metrics for answers, retrieval and agents.

**Author:** Confident AI · **License:** Apache-2.0 · **Lang:** Python · **Tags:** evaluation, testing, pytest · **Checked:** 2026-12-13

### [EuroEval](https://github.com/EuroEval/EuroEval) `Tool`

A benchmark for language models across European languages, with public leaderboards. Use it to see how a model does in your language before you pick it.

🇫🇮 Has a Finnish leaderboard.

**Author:** EuroEval · **License:** MIT · **Lang:** Python · **Site:** https://euroeval.com/ · **Tags:** benchmark, european-languages, leaderboard · **Checked:** 2026-12-13

### [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) `Framework`

A framework for large language model evaluations, built by a public institute for rigorous, repeatable testing.

**Author:** UK AI Security Institute · **License:** MIT · **Lang:** Python · **Tags:** evaluation, benchmarks, python · **Checked:** 2026-12-13

### [Langfuse](https://github.com/langfuse/langfuse) `Tool`

An open-source LLM engineering platform: agent observability, evals and prompt management built on OpenTelemetry. Can be self-hosted.

**Author:** Langfuse · **License:** MIT (ee directories licensed separately) · **Lang:** TypeScript · **Tags:** observability, evals, prompt-management, opentelemetry · **Checked:** 2026-12-13

### [Opik](https://github.com/comet-ml/opik) `Tool`

Tracing, automated evaluations and monitoring for LLM applications, RAG systems and agent workflows. Can be self-hosted.

**Author:** Comet · **License:** Apache-2.0 · **Tags:** tracing, evaluation, monitoring · **Checked:** 2026-12-13

### [promptfoo](https://github.com/promptfoo/promptfoo) `Tool`

Tests prompts, agents and RAG pipelines from a config file, and red-teams them for vulnerabilities. Fits into CI like any other test suite.

**Author:** promptfoo · **License:** MIT · **Lang:** TypeScript · **Tags:** testing, red-teaming, ci · **Checked:** 2026-12-13

## Sandboxes & security

Isolation for the code agents run, and scanners for what can go wrong.

### [E2B](https://github.com/e2b-dev/E2B) `Tool`

Open-source sandboxes for running the code an agent writes in an isolated environment.

**Author:** E2B · **License:** Apache-2.0 · **Tags:** sandbox, code-execution, cloud · **Checked:** 2026-12-13

### [garak](https://github.com/NVIDIA/garak) `Tool`

A vulnerability scanner for LLMs. It probes a model or an application for prompt injection, data leakage and other known failure modes.

**Author:** NVIDIA · **License:** Apache-2.0 · **Lang:** Python · **Tags:** security, vulnerability-scanner, red-teaming · **Checked:** 2026-12-13

### [OpenSandbox](https://github.com/opensandbox-group/OpenSandbox) `Tool`

A sandbox runtime for AI agents that you host yourself, useful when agent code must stay on your own infrastructure.

**Author:** OpenSandbox · **License:** Apache-2.0 · **Lang:** Go · **Tags:** sandbox, runtime, self-hosted · **Checked:** 2026-12-13

### [Sandbox Runtime](https://github.com/anthropics/sandbox-runtime) `Tool`

A lightweight tool that enforces filesystem and network restrictions on any process at the operating-system level, without a container.

**Author:** Anthropic · **License:** Apache-2.0 · **Lang:** TypeScript · **Tags:** sandbox, filesystem, network · **Checked:** 2026-12-13

---

Listing here is not an endorsement, and licenses are recorded as stated by each author on the date shown — verify a project's license and code before using it.

