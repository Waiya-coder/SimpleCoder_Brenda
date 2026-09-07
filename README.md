# SimpleCoder: Building an AI-Powered Coding Assistant from First Principles

## The Problem

AI-powered coding assistants like GitHub Copilot and Claude Code have become ubiquitous, yet most developers use them as black boxes. The systems that power these tools operate through sophisticated agentic loops, semantic code search, and context management strategies that remain largely invisible to users.

When I started using AI coding assistants, I had the same question everyone asks: **How does this actually work?** Not at the surface level, but at the architectural level. How does an LLM read and modify files? How does it search through large codebases semantically? How does it know when a task is complete? How does it avoid running out of tokens mid-conversation?

SimpleCoder is my answer to that question. It's a minimal, end-to-end implementation of an AI coding assistant built from first principles. The goal wasn't to compete with production systems. It was to understand them deeply enough to build one myself.

## What SimpleCoder Does

SimpleCoder is a CLI tool that acts as an AI coding assistant capable of:

- **Reading and writing files** with permission controls to prevent accidental data loss
- **Semantic code search** using AST parsing and embeddings to find functions and classes in context, not just text
- **Agentic reasoning** with a ReAct loop that thinks, acts, and observes until a task is complete
- **Multi-step planning** that breaks complex problems into subtasks and executes them sequentially
- **Context window management** that summarizes conversation history when approaching token limits
- **Model flexibility** via LiteLLM, supporting Claude, GPT-4, Gemini, and others without code changes

## How It Works

### The ReAct Loop: Reasoning and Acting

The core of SimpleCoder is a **ReAct (Reasoning + Acting) loop** inspired by recent research in agentic systems. Instead of asking the LLM to generate all code at once, we:

1. Ask the LLM to reason about what to do next
2. Execute the action (read a file, search the codebase, write code)
3. Feed the result back to the LLM as an observation
4. Repeat until the task is done

This approach is dramatically more reliable than prompt-once-get-answer for complex tasks. The loop continues iteratively, with the LLM learning from failures and adjusting its strategy.

```python
# Simplified structure
while not task_complete and iterations < max_iterations:
    thought = llm.think(context)
    action = parse_action(thought)
    observation = execute_action(action)
    context.add(observation)
```

The beauty of this pattern is that it's transparent. You can watch the agent's reasoning in real time, debug when something goes wrong, and understand exactly why it made each choice.

### Semantic Code Search with AST Chunking

Most code search is dumb. You search for a keyword and get back lines of code, often in the middle of functions. SimpleCoder uses Python's Abstract Syntax Tree (AST) to understand code structure and chunk it semantically.

Instead of splitting code randomly, we:

1. Parse Python files into an AST
2. Extract each function and class as its own unit
3. Generate embeddings for each unit
4. When searching, find semantically similar chunks using embedding similarity

This means when you ask "where is the login function?" the system finds the complete function in context, not a random line containing the word "login." The code stays intact.

If embedding lookups fail or you're not using Python, it gracefully falls back to keyword search. Robustness matters.

### Token-Aware Context Management

Long conversations can blow past token limits. Instead of crashing, SimpleCoder:

1. Tracks token usage continuously
2. When approaching the limit, summarizes older messages (keeping recent ones intact)
3. Uses tiktoken to count accurately
4. Ensures the conversation never becomes incoherent

This is a solved problem in production systems, but it's often overlooked in educational implementations. It's the difference between a toy that works for 30 seconds and a system you can actually use.

### Planning for Complex Tasks

For complex tasks, SimpleCoder can break the goal into steps:

1. Ask the LLM to decompose the task into 3-5 subtasks
2. Parse the response into a structured list
3. Execute each subtask sequentially
4. Show progress as you go

This dramatically improves success rate on multi-step problems. A task like "build a todo app with a CLI interface" becomes tractable when you first plan the structure.

### Permission System: Safety by Default

The agent can modify your filesystem, which is powerful and dangerous. SimpleCoder uses a permission system:

- **one-time mode**: Ask before every action
- **session mode**: Remember your yes/no answers within a session

This balances safety and usability. You're not asked 50 times to create a file, but you're never surprised by unwanted changes.

## Why This Architecture?

Every design decision in SimpleCoder was made deliberately, not by accident:

**ReAct loop over single-shot generation**: Agentic reasoning is more reliable because the LLM can see its mistakes and correct course. This is a fundamental shift in how we use LLMs for complex tasks.

**AST chunking for semantic search**: Natural units of code (functions, classes) should stay intact. This isn't just more accurate, it's also more useful. You get working code, not fragments.

**Token counting and summarization**: Most educational projects ignore context management until they hit the wall. This kills usability. I built it in from the start.

**Pluggable LLM backend**: LiteLLM abstracts away model differences. You can experiment with Claude, GPT-4, or Gemini without rewriting code. This is how production systems think.

**Transparent reasoning**: The agent's thoughts are logged and shown to the user. You can see exactly why it made each decision. This is essential for debugging and learning.

## The Learning Process

Building SimpleCoder taught me:

1. **Agentic systems are fundamentally different** from standard LLM applications. They require loops, state management, and robust error handling.

2. **Token counting matters**. You can't build a long-running agent without understanding exactly how many tokens you've used.

3. **Transparency is a feature**. Showing the agent's reasoning builds trust and makes debugging possible. Black boxes are harder to work with.

4. **Semantic code search requires understanding structure**. Dumb text matching will fail on any real codebase. You need to know what you're searching.

5. **Permissions matter**. If you can modify files, you must ask first. This seems obvious, but many tools skip it.

## How to Use It

```bash
# Simple task
simplecoder "add error handling to main.py"

# With semantic search
simplecoder --use-rag "refactor the authentication system"

# For complex multi-step work
simplecoder --use-planning "build a REST API for a todo app"

# Interactive mode (keeps going)
simplecoder --interactive
```

## What This Represents

SimpleCoder is not production software. It's a learning project that deeply explores how AI coding assistants work under the hood. Every component was built to understand a specific challenge:

- How do we reason about code changes iteratively?
- How do we find the right code in large repositories?
- How do we manage tokens and context?
- How do we stay safe while having powerful abilities?
- How do we support different models transparently?

The implementation is clean, well-documented, and designed to be understood. If you want to know how agentic systems work, this is a good starting point.

## Technical Acknowledgments

This project was developed with deep engagement with LLM capabilities and API design patterns. I built this to understand how tools like Claude Code and GitHub Copilot actually function at an architectural level, not just what they do at the surface.

The ReAct pattern is based on research by Yao et al. (2022). AST-based code chunking follows standard practices in code analysis tools. RAG principles come from Lewis et al. (2020).

All architectural decisions, implementation choices, and problem-solving were my own. The project taught me how these systems think.

## Future Directions

With more time, I'd add:
- Git integration (diffs, commits, branches)
- Multi-language support (JavaScript, TypeScript, Go)
- Actual LLM-powered context summarization
- Multi-agent collaboration
- Session persistence and memory
- Streaming output for real-time feedback

## Why This Matters for My Career

Building SimpleCoder fundamentally changed how I think about AI systems. I stopped thinking of LLMs as magic and started thinking of them as tools that require careful orchestration. I learned that:

- **Architecture matters more than capability**. A clever prompt on a dumb system loses to a simple prompt on a well-designed system every time.
- **Edge cases are where complexity lives**. Handling token limits, permission checks, and fallback behavior is where real engineering happens.
- **Transparency enables learning**. A system that shows its reasoning is a system you can learn from.

This project directly influenced how I approach building systems at scale. It's why I'm drawn to roles like those at Primer (thoughtful, user-centered software design), Waymo (safety-critical systems), and Bain (applying technology to real business problems). I want to keep building systems where the architecture is as important as the output.
