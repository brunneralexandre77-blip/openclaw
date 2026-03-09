#!/bin/bash
# Daily LLM Curriculum Delivery
# Sends Day X of 30-day LLM curriculum at 7:00 AM

TELEGRAM_TOKEN="8647242891:AAFRVmhbNrx5ZE_lNtUnvHcy7qAUroKkTew"
TELEGRAM_CHAT="874099087"

LOG_FILE="/Users/milfred/.openclaw/logs/daily-llm-lesson.log"
mkdir -p /Users/milfred/.openclaw/logs

# Calculate day number (started Feb 24, 2026)
START_DATE="2026-02-24"
TODAY=$(date +%Y-%m-%d)

# Calculate days since start
if [[ "$OSTYPE" == "darwin"* ]]; then
    START_EPOCH=$(date -j -f %Y-%m-%d $START_DATE +%s 2>/dev/null || echo "1708732800")
    CURRENT_EPOCH=$(date -j -f %Y-%m-%d $TODAY +%s)
else
    START_EPOCH=$(date -d $START_DATE +%s 2>/dev/null || echo "1708732800")
    CURRENT_EPOCH=$(date -d $TODAY +%s)
fi

DAY_NUMBER=$(( (CURRENT_EPOCH - START_EPOCH) / 86400 + 1 ))

# Cap at 30 days
if [ $DAY_NUMBER -gt 30 ]; then
    echo "[$TODAY] LLM Curriculum complete (30 days reached)" >> $LOG_FILE
    exit 0
fi

# Curriculum content
case $DAY_NUMBER in
    1)
        TITLE="Introduction to Large Language Models"
        CONTENT="What are LLMs and how do they work? Key concepts: transformers, attention mechanisms, training data."
        ;;
    2)
        TITLE="Transformer Architecture Deep Dive"
        CONTENT="Understanding self-attention, multi-head attention, positional encoding. The breakthrough that enabled modern LLMs."
        ;;
    3)
        TITLE="Tokenization and Embeddings"
        CONTENT="How text becomes numbers: BPE, WordPiece, SentencePiece. Why tokenization matters for model performance."
        ;;
    4)
        TITLE="Training LLMs: Pre-training vs Fine-tuning"
        CONTENT="The two-phase training process. Self-supervised learning, next-token prediction, instruction tuning."
        ;;
    5)
        TITLE="Prompt Engineering Fundamentals"
        CONTENT="Zero-shot, few-shot, chain-of-thought prompting. How to communicate effectively with LLMs."
        ;;
    6)
        TITLE="Context Windows and Attention"
        CONTENT="Why context length matters, attention mechanisms, handling long documents."
        ;;
    7)
        TITLE="Model Evaluation and Benchmarks"
        CONTENT="How to measure LLM performance: perplexity, BLEU, human evaluation, specialized benchmarks."
        ;;
    8)
        TITLE="LLM Limitations and Hallucinations"
        CONTENT="Understanding what LLMs can't do. Factuality, reasoning, bias, and safety concerns."
        ;;
    9)
        TITLE="Retrieval-Augmented Generation (RAG)"
        CONTENT="Connecting LLMs to external knowledge. Vector databases, embeddings, chunking strategies."
        ;;
    10)
        TITLE="Fine-tuning and Parameter-Efficient Methods"
        CONTENT="LoRA, QLoRA, adapters. How to customize models without full retraining."
        ;;
    11)
        TITLE="Inference Optimization"
        CONTENT="KV caching, quantization, speculative decoding. Making LLMs faster and cheaper."
        ;;
    12)
        TITLE="Multimodal LLMs"
        CONTENT="Vision-language models, audio processing. GPT-4V, Claude 3, Gemini capabilities."
        ;;
    13)
        TITLE="LLM Safety and Alignment"
        CONTENT="RLHF, constitutional AI, red teaming. Making models helpful, harmless, honest."
        ;;
    14)
        TITLE="Open Source vs Closed Source Models"
        CONTENT="Comparing GPT-4, Claude, Gemini vs Llama, Mistral, Falcon. When to use which."
        ;;
    15)
        TITLE="Building LLM Applications"
        CONTENT="Architecture patterns, API design, error handling. Production considerations."
        ;;
    16)
        TITLE="Cost Optimization Strategies"
        CONTENT="Model routing, caching, batching. Reducing API costs by 90%+."
        ;;
    17)
        TITLE="LLM Agents and Tool Use"
        CONTENT="Function calling, ReAct pattern, multi-agent systems. Beyond text generation."
        ;;
    18)
        TITLE="Evaluating Your LLM Application"
        CONTENT="A/B testing, user feedback, monitoring. Continuous improvement in production."
        ;;
    19)
        TITLE="Future of LLMs"
        CONTENT="Emerging trends, research directions, what to expect in 2025-2026."
        ;;
    20)
        TITLE="Building Your First LLM Project"
        CONTENT="End-to-end walkthrough. From idea to deployed application."
        ;;
    21)
        TITLE="Review: Core Concepts"
        CONTENT="Comprehensive review of transformer architecture, training, and prompting."
        ;;
    22)
        TITLE="Review: Practical Skills"
        CONTENT="Hands-on practice with prompt engineering and fine-tuning concepts."
        ;;
    23)
        TITLE="Review: Advanced Topics"
        CONTENT="RAG, agents, multimodal capabilities in practice."
        ;;
    24)
        TITLE="Review: Safety and Ethics"
        CONTENT="Responsible AI practices, bias mitigation, safety testing."
        ;;
    25)
        TITLE="Review: Production Deployment"
        CONTENT="Scaling, monitoring, cost management in real applications."
        ;;
    26)
        TITLE="Capstone Project Planning"
        CONTENT="Design your own LLM application. Requirements and architecture."
        ;;
    27)
        TITLE="Capstone: Implementation"
        CONTENT="Build day. Hands-on development with support resources."
        ;;
    28)
        TITLE="Capstone: Testing and Refinement"
        CONTENT="Evaluate, iterate, improve your application."
        ;;
    29)
        TITLE="Capstone: Documentation and Launch"
        CONTENT="Polish your project, write documentation, prepare for sharing."
        ;;
    30)
        TITLE="Course Completion and Next Steps"
        CONTENT="Review what you learned, certification options, continued learning paths."
        ;;
    *)
        TITLE="Day $DAY_NUMBER"
        CONTENT="See full curriculum at: learning/LLM_30_DAY_CURRICULUM.md"
        ;;
esac

# Send lesson
TIME_NOW=$(date '+%H:%M %Z')

LESSON_MSG="📚 <b>LLM Daily Lesson - Day $DAY_NUMBER/30</b>

<b>$TITLE</b>

$CONTENT

<b>Exercise:</b> Spend 15-30 minutes today exploring this topic. Look for real-world examples in tools you use.

<i>Full curriculum: learning/LLM_30_DAY_CURRICULUM.md
Generated: $TIME_NOW</i>"

RESPONSE=$(curl -s -X POST "https://api.telegram.org/bot$TELEGRAM_TOKEN/sendMessage" \
    -d "chat_id=$TELEGRAM_CHAT" \
    -d "text=$LESSON_MSG" \
    -d "parse_mode=HTML" \
    -w "\nHTTP_CODE:%{http_code}" 2>&1)

HTTP_CODE=$(echo "$RESPONSE" | grep "HTTP_CODE:" | cut -d: -f2 | tr -d '[:space:]')

if [ "$HTTP_CODE" = "200" ]; then
    echo "[$TODAY $TIME_NOW] ✅ LLM Lesson Day $DAY_NUMBER sent" >> $LOG_FILE
    echo "SUCCESS"
else
    echo "[$TODAY $TIME_NOW] ❌ Failed to send LLM Lesson (HTTP $HTTP_CODE)" >> $LOG_FILE
    echo "$RESPONSE" >> $LOG_FILE
    echo "FAILED"
fi