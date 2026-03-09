#!/bin/bash
# Daily MCP (Model Context Protocol) Course
# Sends daily MCP lessons at 7:30 AM

TELEGRAM_TOKEN="8647242891:AAFRVmhbNrx5ZE_lNtUnvHcy7qAUroKkTew"
TELEGRAM_CHAT="874099087"

LOG_FILE="/Users/milfred/.openclaw/logs/daily-mcp-lesson.log"
mkdir -p /Users/milfred/.openclaw/logs

# Calculate day number (started Feb 24, 2026)
START_DATE="2026-02-24"
TODAY=$(date +%Y-%m-%d)

if [[ "$OSTYPE" == "darwin"* ]]; then
    START_EPOCH=$(date -j -f %Y-%m-%d $START_DATE +%s 2>/dev/null || echo "1708732800")
    CURRENT_EPOCH=$(date -j -f %Y-%m-%d $TODAY +%s)
else
    START_EPOCH=$(date -d $START_DATE +%s 2>/dev/null || echo "1708732800")
    CURRENT_EPOCH=$(date -d $TODAY +%s)
fi

DAY_NUMBER=$(( (CURRENT_EPOCH - START_EPOCH) / 86400 + 1 ))

# 14-day MCP curriculum
case $DAY_NUMBER in
    1)
        TITLE="MCP Introduction & Architecture"
        CONTENT="What is Model Context Protocol? Core concepts: servers, clients, transports. Why MCP matters for AI integration."
        EXERCISE="Read the MCP specification overview at modelcontextprotocol.io"
        ;;
    2)
        TITLE="MCP Protocol Messages"
        CONTENT="Request/response patterns, notifications, errors. JSON-RPC 2.0 foundation. Message types and structures."
        EXERCISE="Examine example MCP messages in the documentation"
        ;;
    3)
        TITLE="Building Your First MCP Server"
        CONTENT="Server lifecycle, capability declaration, request handlers. Python SDK walkthrough."
        EXERCISE="Set up the MCP Python SDK: pip install mcp"
        ;;
    4)
        TITLE="MCP Resources & Data Exposure"
        CONTENT="How servers expose data to AI models. Resource URIs, MIME types, content types."
        EXERCISE="Create a simple resource that returns system information"
        ;;
    5)
        TITLE="MCP Tools & Function Calling"
        CONTENT="Exposing functions to AI models. Tool schemas, validation, execution."
        EXERCISE="Implement a calculator tool that AI can call"
        ;;
    6)
        TITLE="MCP Prompts & Workflows"
        CONTENT="Pre-defined prompts and workflows. Prompt arguments, templating, composition."
        EXERCISE="Create a prompt template for code review"
        ;;
    7)
        TITLE="Authentication & Security"
        CONTENT="OAuth, API keys, transport security. Best practices for production MCP servers."
        EXERCISE="Review security guidelines in MCP documentation"
        ;;
    8)
        TITLE="Advanced Server Patterns"
        CONTENT="Progressive enhancement, sampling, roots. Building sophisticated MCP integrations."
        EXERCISE="Implement sampling for LLM-powered tool responses"
        ;;
    9)
        TITLE="MCP Clients & Integration"
        CONTENT="How clients discover and use MCP servers. Client implementation patterns."
        EXERCISE="Build a simple MCP client that connects to your server"
        ;;
    10)
        TITLE="Error Handling & Debugging"
        CONTENT="Common errors, debugging strategies, logging. Troubleshooting MCP applications."
        EXERCISE="Add comprehensive error handling to your MCP server"
        ;;
    11)
        TITLE="Production Deployment"
        CONTENT="Deploying MCP servers, scaling, monitoring. Production considerations."
        EXERCISE="Deploy your MCP server to a local or cloud environment"
        ;;
    12)
        TITLE="Real-World MCP Examples"
        CONTENT="Case studies: GitHub MCP, filesystem MCP, database MCP. Learning from existing implementations."
        EXERCISE="Study the official MCP reference servers on GitHub"
        ;;
    13)
        TITLE="MCP vs Traditional APIs"
        CONTENT="Comparing MCP to REST, GraphQL. When to use MCP vs traditional approaches."
        EXERCISE="Evaluate a current API you use - would MCP make sense?"
        ;;
    14)
        TITLE="Building Production-Ready MCP Integration"
        CONTENT="End-to-end project. Design, implement, test, and deploy an MCP server for a real use case."
        EXERCISE="Start your capstone MCP project"
        ;;
    *)
        echo "[$TODAY] MCP Course complete (14 days reached)" >> $LOG_FILE
        exit 0
        ;;
esac

# Send lesson
TIME_NOW=$(date '+%H:%M %Z')

LESSON_MSG="🛠️ <b>MCP Daily Course - Day $DAY_NUMBER/14</b>

<b>$TITLE</b>

$CONTENT

<b>Exercise:</b> $EXERCISE

<i>Full guide: learning/MCP_DEEP_DIVE.md
Generated: $TIME_NOW</i>"

RESPONSE=$(curl -s -X POST "https://api.telegram.org/bot$TELEGRAM_TOKEN/sendMessage" \
    -d "chat_id=$TELEGRAM_CHAT" \
    -d "text=$LESSON_MSG" \
    -d "parse_mode=HTML" \
    -w "\nHTTP_CODE:%{http_code}" 2>&1)

HTTP_CODE=$(echo "$RESPONSE" | grep "HTTP_CODE:" | cut -d: -f2 | tr -d '[:space:]')

if [ "$HTTP_CODE" = "200" ]; then
    echo "[$TODAY $TIME_NOW] ✅ MCP Course Day $DAY_NUMBER sent" >> $LOG_FILE
    echo "SUCCESS"
else
    echo "[$TODAY $TIME_NOW] ❌ Failed to send MCP Course (HTTP $HTTP_CODE)" >> $LOG_FILE
    echo "$RESPONSE" >> $LOG_FILE
    echo "FAILED"
fi