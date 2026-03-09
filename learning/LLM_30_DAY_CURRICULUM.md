# 30-Day LLM Mastery Curriculum
## For Alex - February 2026

---

## 📚 CURRICULUM OVERVIEW

**Goal:** 1% better every day → 30% improvement in LLM understanding and application
**Format:** Daily 15-30 minute lessons with practical exercises
**Prerequisites:** Basic programming knowledge, curiosity about AI

---

## WEEK 1: FOUNDATIONS (Days 1-7)

### Day 1: What Are Large Language Models?
**Concept:** Understanding the basics of LLMs
**Topics:**
- Definition: Neural networks trained on vast text data
- Key capabilities: text generation, understanding, reasoning
- Examples: GPT-4, Claude, Llama, Qwen
- Difference from traditional AI

**Exercise:** List 5 tasks you do daily that an LLM could assist with
**Reading:** [Intro to LLMs - Anthropic](https://www.anthropic.com/research)

---

### Day 2: The Transformer Architecture
**Concept:** The breakthrough that made modern LLMs possible
**Topics:**
- Before Transformers: RNNs and their limitations
- The "Attention Is All You Need" paper (2017)
- Key innovation: Self-attention mechanism
- Why Transformers scale better

**Exercise:** Watch 3Blue1Brown's Transformer video (20 min)
**Resource:** https://www.youtube.com/watch?v=wjZofJX0vr4

---

### Day 3: Tokenization - How LLMs Read Text
**Concept:** Converting text to numbers
**Topics:**
- What are tokens? (words, subwords, characters)
- Tokenizers: BPE, WordPiece, SentencePiece
- Why "hello" might be 1-3 tokens depending on the model
- Context windows and token limits

**Exercise:** Use OpenAI's Tokenizer to see how different texts are split
**Tool:** https://platform.openai.com/tokenizer

---

### Day 4: Training Basics - How LLMs Learn
**Concept:** From random to intelligent
**Topics:**
- Pre-training: Learning from internet-scale data
- Next-token prediction as the core task
- Training compute requirements (GPU clusters, $millions)
- The scaling laws: more data + more compute = better models

**Exercise:** Calculate: If a model sees 1 trillion tokens and trains for 30 days on 10,000 GPUs, how many tokens per GPU per day?

---

### Day 5: Inference - How LLMs Generate Text
**Concept:** From training to answering your questions
**Topics:**
- Autoregressive generation (one token at a time)
- Temperature: creativity vs consistency
- Top-p (nucleus) sampling
- Max tokens and stopping conditions

**Exercise:** Experiment with different temperature settings (0.0, 0.7, 1.0, 1.5) on the same prompt
**Prompt:** "Write a creative story about a robot discovering emotions"

---

### Day 6: Prompt Engineering Fundamentals
**Concept:** Communicating effectively with LLMs
**Topics:**
- Clear instructions beat clever prompts
- Role prompting ("You are an expert...")
- Few-shot examples
- Chain-of-thought reasoning

**Exercise:** Take a vague prompt and improve it using 3 techniques
**Example:** "Explain quantum physics" → Role + Structure + Examples

---

### Day 7: Week 1 Review & Integration
**Activity:** 
- Review all Week 1 concepts
- Complete the Week 1 quiz (see /exercises/week1-quiz.md)
- Write a 1-page summary of what you learned

**Deliverable:** Personal "LLM Fundamentals" cheat sheet

---

## WEEK 2: ARCHITECTURE & TRAINING (Days 8-14)

### Day 8: Attention Mechanisms Deep Dive
**Concept:** The heart of Transformers
**Topics:**
- Query, Key, Value (Q, K, V) matrices
- Attention scores and softmax
- Multi-head attention
- Why attention is powerful: capturing long-range dependencies

**Exercise:** Draw a simple attention diagram showing how "it" refers to different words in context
**Resource:** Illustrated Transformer (Jay Alammar)

---

### Day 9: Model Sizes & Parameter Counts
**Concept:** Why size matters (and why it doesn't always)
**Topics:**
- Parameters: 7B, 13B, 70B, 175B models
- Memory requirements for different sizes
- Quantization: running big models on small hardware
- Distillation: smaller models learning from bigger ones

**Exercise:** Calculate VRAM needed for a 70B model at different precisions (FP16, INT8, INT4)

---

### Day 10: Fine-Tuning & Adaptation
**Concept:** Customizing models for specific tasks
**Topics:**
- Supervised Fine-Tuning (SFT)
- Instruction tuning
- Domain adaptation
- When to fine-tune vs use prompting

**Exercise:** Identify 3 scenarios where fine-tuning would be better than prompting
**Reading:** [Fine-Tuning LLMs - Hugging Face](https://huggingface.co/docs/transformers/training)

---

### Day 11: RLHF - Reinforcement Learning from Human Feedback
**Concept:** Making LLMs helpful and harmless
**Topics:**
- The three phases: SFT → Reward Model → RL
- Why RLHF matters: alignment with human values
- Constitutional AI (Anthropic's approach)
- Limitations and criticisms

**Exercise:** Compare responses from a base model vs an RLHF-tuned model to the same prompt
**Resource:** [InstructGPT Paper](https://arxiv.org/abs/2203.02155)

---

### Day 12: Evaluating LLMs
**Concept:** How do we know if an LLM is good?
**Topics:**
- Benchmarks: MMLU, HumanEval, HellaSwag
- Leaderboards: LMSYS Chatbot Arena, Open LLM Leaderboard
- Beyond benchmarks: human evaluation
- The challenges of LLM evaluation

**Exercise:** Visit LMSYS Chatbot Arena and compare two models on a task you care about
**URL:** https://chat.lmsys.org/

---

### Day 13: Running LLMs Locally
**Concept:** Taking control of your AI
**Topics:**
- Ollama: easiest local LLM setup
- Llama.cpp: running on CPU
- vLLM: high-throughput inference
- Hardware requirements and trade-offs

**Exercise:** Install Ollama and run Llama 3.1:8b locally
**Commands:**
```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama pull llama3.1:8b
ollama run llama3.1:8b
```

---

### Day 14: Week 2 Review
**Activity:**
- Review architecture concepts
- Complete Week 2 practical: Run a local model and compare to Claude
- Document your findings

**Deliverable:** Comparison report: Local vs Cloud LLMs

---

## WEEK 3: APPLICATIONS & USE CASES (Days 15-21)

### Day 15: LLMs for Coding
**Concept:** AI pair programming
**Topics:**
- Code completion (GitHub Copilot)
- Code explanation and documentation
- Bug detection and fixing
- Code review and refactoring

**Exercise:** Use an LLM to:
1. Explain a complex code snippet
2. Find bugs in provided code
3. Refactor code for better readability

---

### Day 16: LLMs for Content Creation
**Concept:** Scaling content production
**Topics:**
- Writing assistance and editing
- SEO optimization
- Multi-format content (blog, social, email)
- Maintaining brand voice at scale

**Exercise:** Create a content brief and generate 3 variations of a blog post
**Apply to:** Your TikTok/Instagram carousel project

---

### Day 17: LLMs for Data Analysis
**Concept:** Making sense of data with AI
**Topics:**
- Natural language to SQL
- Data cleaning and transformation
- Generating visualizations
- Exploratory data analysis

**Exercise:** Upload a CSV and ask an LLM to analyze it and suggest insights
**Tool:** Claude.ai with file upload

---

### Day 18: LLMs for Automation
**Concept:** Building autonomous systems
**Topics:**
- Agent frameworks (AutoGPT, BabyAGI)
- Multi-step task completion
- Tool use and API calling
- Decision-making loops

**Exercise:** Design an automation workflow using LLMs
**Example:** Automated social media management system

---

### Day 19: Multi-Modal LLMs
**Concept:** Beyond text - vision, audio, video
**Topics:**
- Vision-language models (GPT-4V, Claude Vision)
- Image understanding and generation
- Audio processing and generation
- Video understanding

**Exercise:** Use a vision model to analyze 3 images and extract structured data

---

### Day 20: LLMs in Production
**Concept:** Real-world deployment considerations
**Topics:**
- Latency and throughput optimization
- Cost management and token economics
- Monitoring and observability
- Error handling and fallbacks

**Exercise:** Calculate the cost of running a production LLM feature for 10,000 users/month

---

### Day 21: Week 3 Review
**Activity:**
- Identify 3 LLM applications relevant to your work
- Sketch architecture diagrams for each
- Prioritize which to implement first

**Deliverable:** Personal LLM application roadmap

---

## WEEK 4: ADVANCED TOPICS (Days 22-28)

### Day 22: Retrieval-Augmented Generation (RAG)
**Concept:** Giving LLMs access to your data
**Topics:**
- Why RAG matters: knowledge cutoff and hallucinations
- Vector databases: Pinecone, Weaviate, Chroma
- Chunking strategies
- Embedding models and similarity search

**Exercise:** Build a simple RAG system with your own documents
**Framework:** LangChain or LlamaIndex

---

### Day 23: Function Calling & Tool Use
**Concept:** LLMs that can take action
**Topics:**
- Function calling APIs
- Structured outputs (JSON mode)
- Connecting LLMs to APIs
- Tool selection and chaining

**Exercise:** Create an LLM that can:
1. Check the weather
2. Search the web
3. Send a message

---

### Day 24: 🎯 DEEP DIVE: Model Context Protocol (MCP)
**Concept:** The emerging standard for LLM context management
**Topics:**

#### **What is MCP?**
Model Context Protocol is an open standard that enables seamless integration between LLM applications and external data sources, tools, and services. Think of it as "USB-C for AI applications" - a universal connector.

#### **Why MCP Matters:**
- **Interoperability:** Connect any LLM app to any data source
- **Security:** Standardized authentication and permissions
- **Flexibility:** Swap models or tools without rewriting integrations
- **Ecosystem:** Growing library of pre-built connectors

#### **Core Components:**
1. **Context Providers:** Data sources (files, APIs, databases)
2. **Context Consumers:** LLM applications (Claude, custom apps)
3. **Protocol Layer:** Standardized communication format
4. **Discovery:** Automatic capability detection

#### **How MCP Works:**
```
┌──────────────────┐     MCP      ┌─────────────────┐
│  Your LLM App    │◄────────────►│  Data Sources   │
│  (Claude, etc)   │   Protocol   │  (Files, APIs)  │
└──────────────────┘              └─────────────────┘
         │                                │
         │    1. Discovery: "What can     │
         │       you provide?"            │
         │                                │
         │    2. Request: "Give me        │
         │       context about X"         │
         │                                │
         │    3. Response: Structured     │
         │       context data             │
         │                                │
```

#### **MCP Use Cases:**
- **Code Intelligence:** Connect IDE to documentation, git history, logs
- **Knowledge Management:** Enterprise search across all company data
- **Automation:** LLM agents with access to business systems
- **Personal AI:** Your AI assistant with access to YOUR data

#### **MCP vs Traditional Integration:**
| Traditional | MCP |
|-------------|-----|
| Custom code for each connection | One protocol, many connectors |
| Brittle, breaks on updates | Standardized, stable |
| Vendor lock-in | Open standard |
| Hard to swap components | Modular by design |

#### **Building with MCP:**
```python
# Example MCP client usage
from mcp import Client

client = Client()
# Connect to filesystem provider
await client.connect("filesystem", {
    "path": "/my/documents"
})

# Get context for LLM
context = await client.get_context(
    query="Find information about project X",
    max_tokens=4000
)

# Use with your LLM
response = await llm.generate(
    prompt="Summarize this project",
    context=context
)
```

#### **MCP Ecosystem:**
- **Official:** https://modelcontextprotocol.io/
- **GitHub:** github.com/modelcontextprotocol
- **Connectors:** Filesystem, GitHub, Slack, PostgreSQL, etc.
- **SDKs:** Python, TypeScript, Rust

#### **MCP & Your Projects:**

**Mission Control (#16):**
- Use MCP to connect to local files, OpenClaw config
- Enable LLM to browse project outputs
- Integrate with scheduler, task runner

**Content Automation (#14, #17):**
- MCP connector to your media library
- Automatic asset discovery
- Context-aware content generation

**Trading Bot (Gordon):**
- MCP for market data feeds
- Connect to exchange APIs via standard protocol
- Unified data access layer

#### **Practical Exercise:**
1. Visit https://modelcontextprotocol.io/
2. Explore available connectors
3. Identify 3 connectors relevant to your work
4. Sketch integration architecture

**Resources:**
- [MCP Specification](https://spec.modelcontextprotocol.io/)
- [MCP Quickstart](https://modelcontextprotocol.io/quickstart)
- [Anthropic MCP Announcement](https://www.anthropic.com/news/model-context-protocol)

---

### Day 25: Agents and Multi-Agent Systems
**Concept:** Autonomous AI systems
**Topics:**
- Single-agent architectures
- Multi-agent collaboration
- Agent communication protocols
- Planning and reasoning frameworks

**Exercise:** Design a 3-agent system for content creation:
1. Research Agent
2. Writing Agent  
3. Editor Agent

---

### Day 26: Safety and Alignment
**Concept:** Responsible AI development
**Topics:**
- Jailbreaking and prompt injection
- Hallucinations and how to mitigate
- Bias in LLMs
- Red-teaming and safety testing

**Exercise:** Try to "jailbreak" a local model (ethically) and document what works/doesn't

---

### Day 27: Future of LLMs
**Concept:** What's coming next
**Topics:**
- Current research directions
- GPT-5, Claude Next, Gemini Ultra
- Test-time compute and reasoning
- The path to AGI (and whether we want it)

**Exercise:** Write predictions for LLM capabilities in 2026, 2027, 2030

---

### Day 28: Week 4 Review
**Activity:**
- Implement one advanced technique
- Complete final project proposal
- Prepare for Week 5 application phase

**Deliverable:** Advanced LLM techniques implementation report

---

## WEEK 5: INTEGRATION & APPLICATION (Days 29-30)

### Day 29: Building Your LLM-Powered Application
**Concept:** Apply everything you've learned
**Activity:**
- Choose one project from your roadmap
- Design full architecture
- Identify required tools and APIs
- Create implementation plan

**Options:**
1. Enhanced Mission Control with MCP integration
2. Automated content pipeline with RAG
3. Personal knowledge assistant
4. Custom trading analysis tool

---

### Day 30: Course Completion & Next Steps
**Activity:**
- Review 30-day journey
- Document key learnings
- Update project roadmaps with new capabilities
- Plan continued learning path

**Final Deliverables:**
1. Personal LLM capabilities assessment
2. 90-day LLM application roadmap
3. List of experiments to run
4. Community/resources for ongoing learning

---

## 📋 DAILY STRUCTURE

Each day follows this pattern:

1. **Learn** (15 min): Read/watch the lesson
2. **Exercise** (10-15 min): Complete hands-on activity
3. **Reflect** (5 min): Write one key takeaway
4. **Apply** (ongoing): Look for real-world applications

---

## 🛠️ TOOLS & RESOURCES

**Essential Tools:**
- Claude.ai or ChatGPT for experimentation
- Ollama for local models
- Hugging Face for models and datasets
- LM Studio for GUI-based local inference

**Key Resources:**
- [Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) - Jay Alammar
- [LLM University](https://www.cohere.com/llm-university) - Cohere
- [Prompt Engineering Guide](https://www.promptingguide.ai/) - DAIR.AI
- [MCP Documentation](https://modelcontextprotocol.io/) - Anthropic

**Communities:**
- r/LocalLLaMA (Reddit)
- Latent Space Discord
- MLOps Community

---

## 📊 TRACKING YOUR PROGRESS

Create a document at `/learning/llm-progress.md` with:

```markdown
# My LLM Learning Journey

## Week 1: Foundations ✅
- [x] Day 1: What are LLMs?
- [x] Day 2: Transformers
...
- Reflection: 
- Key Insight:

## Week 2: Architecture...
```

---

## 🎯 SUCCESS METRICS

By Day 30, you should be able to:
- [ ] Explain transformer architecture to a non-technical person
- [ ] Run a 70B model locally (or understand why you can't)
- [ ] Build a RAG system for your documents
- [ ] Design an LLM-powered application architecture
- [ ] Understand and apply MCP in your projects
- [ ] Evaluate LLM outputs critically
- [ ] Stay current with LLM developments independently

---

*30-Day LLM Mastery Curriculum - Created for Alex - Feb 2026*
