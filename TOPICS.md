# AI Learning Circle — Growing topic bank

Updated: 2026-12-10

43 candidate topics across 6 themes. The 14-session curriculum is a starting path; choose further topics according to the group's questions and experience. Some topics deepen material in the initial sessions, and others introduce a new experiment or project.

A topic can become a short discussion, a full session, or a project across several sessions. All items below start as **Idea**.

## Keep it growing

When adding an idea, record:

- The question we want to answer.
- A short description and any prerequisites.
- A small experiment we can run together.
- The evidence we would collect: quality, behavior, cost, latency, or failure cases.

As ideas progress, use **Idea → Ready to try → Explored → Published** and link the resulting lab and write-up. The HTML page provides a browsable snapshot of this topic bank.

## Look inside the model

Optional deep dives that connect the everyday behavior of an LLM to the mechanisms underneath it.

### Neural networks

Understand layers, weights, activations, and how a network turns inputs into predictions. Start with a tiny example that can be drawn and inspected.

**Possible experiment:** Train a small classifier on synthetic data and visualize how its predictions change.

### How models learn

Explore loss functions, gradient descent, backpropagation, pretraining, and the distinction between training and inference.

**Possible experiment:** Change the learning rate in a tiny training example and compare the loss curves.

### Tokenization

Learn how text becomes tokens, why token counts differ across languages and code, and how this affects context budgets and cost.

**Possible experiment:** Tokenize prose, source code, Hungarian text, and unusual strings; compare the splits and token counts.

### Embeddings and vector spaces

Explore how models represent similarity, what distances mean, and why similar vectors are useful without guaranteeing equivalent meaning.

**Possible experiment:** Plot embeddings for a small collection of sentences and inspect surprising nearest neighbors.

### Attention

Understand queries, keys, values, and attention weights through a small worked example. Discuss what an attention map can and cannot explain.

**Possible experiment:** Compute attention over a few tokens and visualize how changing one token changes the weights.

### Transformers

Connect token embeddings, positional information, attention, feed-forward layers, and residual connections into the architecture behind many language models.

**Possible experiment:** Walk through one small transformer block, then connect its parts to next-token prediction.

### Sampling and decoding

Explore temperature, top-p, greedy decoding, and why repeated requests can produce different answers. Compare factual and creative tasks.

**Possible experiment:** Repeat the same tasks with different supported sampling settings and compare variability and accuracy.

## Shape prompts, context, and knowledge

Learn how to give a model the information it needs, organize that information, and measure whether it helped.

### Prompt engineering

Practice clear objectives, examples, constraints, and output formats. Evaluate prompt changes on a shared task instead of relying on one impressive response.

**Possible experiment:** Compare several prompt versions on a small evaluation set and record their failure patterns.

### Context engineering

Design the full information supplied to a model: instructions, user input, retrieved documents, tool results, and conversation history within a limited budget.

**Possible experiment:** Build a context workbench that compares different selections of the same documents and conversation history.

### Chunking and retrieval experiments

Explore document boundaries, chunk size, overlap, metadata filters, and how retrieval quality affects the final answer.

**Possible experiment:** Compare three chunking strategies using questions with known supporting passages.

### Hybrid search and reranking

Combine keyword and vector search, then rerank candidates. Investigate cases where exact names, identifiers, and semantic similarity need different approaches.

**Possible experiment:** Run the same questions through keyword, vector, and hybrid search and compare retrieved evidence.

### Long context versus RAG

Compare supplying a whole document collection with retrieving selected passages. Examine cost, latency, irrelevant information, and missed evidence.

**Possible experiment:** Answer a shared question set using both approaches and score correctness, citations, cost, and speed.

### Memory and personalization

Distinguish conversation history, durable user preferences, and stored task knowledge. Explore updating, forgetting, and inspecting remembered information.

**Possible experiment:** Add editable preferences to an assistant and test whether an outdated preference can be corrected or removed.

### Context compaction

Explore summarizing history and selecting relevant state when a conversation exceeds its budget. Check which details get lost and how they affect later tasks.

**Possible experiment:** Compare a full conversation, a summary, and selected messages on questions that require earlier details.

## Build the runtime around an agent

Make the moving parts explicit before adding a framework: execution, state, tools, decisions, and coordination.

### Building an agent harness

Create the runtime around a model: the execution loop, context assembly, tool registry, tool execution, state, limits, and logging. Distinguish this runtime from a separate evaluation harness.

**Possible experiment:** Build a minimal agent harness with two tools, an iteration limit, a request budget, and an inspectable run log.

### Building an orchestrator

Coordinate tasks, agents, and workflows using explicit state, routing rules, handoffs, and failure paths. Understand how orchestration differs from the runtime of an individual agent.

**Possible experiment:** Implement a small orchestrator in plain Python, then compare it with a LangGraph version.

### Tool contracts and tool design

Design tools with clear inputs, output schemas, side effects, errors, and permission boundaries. Explore how ambiguous tools cause avoidable agent mistakes.

**Possible experiment:** Give an agent two versions of the same tool and compare argument errors, tool selection, and recovery.

### Planning, reflection, and stopping

Explore explicit task plans, critique steps, and revision loops. Measure when additional model calls improve results and when they add overhead.

**Possible experiment:** Compare a direct attempt with a bounded plan-and-review workflow using the same tasks and budget.

### Durable execution and human checkpoints

Persist workflow state so work can pause, resume, and recover after a restart. Track completed actions so resuming does not repeat their effects.

**Possible experiment:** Pause a workflow for review, restart the process, and resume it without duplicating a completed mock action.

### Multi-agent handoffs

Explore delegation, shared state, clear deliverables, and conflicting agent outputs. Learn how to coordinate specialists and inspect the handoff boundaries.

**Possible experiment:** Compare a single agent with a researcher–writer–reviewer team and log the context exchanged at each handoff.

### Coding-agent workflows

Study repository context, task decomposition, patches, checks, and review. Practice defining a small change and assessing the resulting code.

**Possible experiment:** Ask a coding agent to modify a small demo repository, then inspect the diff and run meaningful checks.

## Keep systems reliable and affordable

Turn outages, budgets, slow responses, and inconsistent answers into concrete engineering experiments.

### Architecture for a hosted chatbot

How should our terminal chatbot grow into a small hosted application? Separate the browser, API, conversation logic, and provider/storage responsibilities. Explore files, a shared ChatService, request and response schemas, per-user conversation storage, and backend configuration. Start with the runnable terminal chatbot.

**Possible experiment:** Extract conversation behavior into a service used by both the CLI and a small HTTP API. Add persistent conversations and test that users can reset only their own history. Record regression results, request latency, token usage, and which state survives a restart.

### Provider failover and routing

Build a provider-independent interface that switches to a compatible fallback when a provider is unavailable. Preserve workflow state, check supported capabilities, and avoid replaying completed tool actions.

**Possible experiment:** Simulate an outage in provider A, switch to provider B, and verify output validity and that a completed mock action runs only once.

### Routing by task, cost, and capability

Choose a model according to the task, quality target, context length, tool support, latency, and budget. Compare routing rules with a single-model baseline.

**Possible experiment:** Route extraction and analysis tasks to different models and compare total cost and task success.

### Streaming and partial failures

Understand incremental responses, cancellation, timeouts, and failures after output has already reached the user. Decide how to communicate a restart or incomplete result.

**Possible experiment:** Interrupt a mock stream halfway through and test how the application presents recovery without silently joining incompatible answers.

### Retries, timeouts, and idempotency

Explore retryable errors, backoff, rate limits, and bounded attempts. Distinguish retrying a model request from repeating an action with external effects.

**Possible experiment:** Inject temporary errors into a mock tool and verify that retries respect a limit and do not duplicate an action.

### Caching and batching

Compare prompt-prefix caching, application response caches, and batching. Explore when reuse saves work and when stale data or user-specific information makes it inappropriate.

**Possible experiment:** Measure repeated requests with and without supported caching, then test invalidation after source data changes.

### Tracing and observability

Follow a request through retrieval, model calls, routing, and tool execution. Capture enough information to diagnose failures while controlling sensitive data in logs.

**Possible experiment:** Add a trace to a multi-step lab and use it to locate an intentionally introduced slow or incorrect step.

### Evaluation harnesses and regression testing

Build repeatable checks for model quality, agent task completion, tool use, and changes over time. Include human judgment where automated scoring is insufficient.

**Possible experiment:** Run two agent versions on a fixed task set, compare multiple runs, and flag a deliberately introduced regression.

## Guardrails, security, and human control

Study concrete boundaries and test their behavior. Keep safety checks close to the data and actions they govern.

### AI guardrails

Design layered checks for inputs, retrieved content, tool calls, and outputs. Distinguish model-based screening from deterministic validation and enforced permissions.

**Possible experiment:** Add an output schema, a tool allowlist, and a review checkpoint to an agent; test each with adversarial cases.

### Prompt injection and untrusted content

Investigate instructions hidden in documents, webpages, and tool results. Map where trusted instructions and untrusted information enter the system.

**Possible experiment:** Insert a malicious instruction into a synthetic document and test application-level controls around tool access.

### Least privilege and sandboxing

Give tools only the files, credentials, network access, and operations they need. Explore how isolation limits the effects of an incorrect model decision.

**Possible experiment:** Run a file-editing tool inside a disposable directory and test that it cannot modify anything outside its allowed scope.

### Structured output and safe handling

Check schemas, semantic correctness, and how generated content is used downstream. Treat model output as data that needs validation before execution or display.

**Possible experiment:** Test outputs containing invalid fields, unsafe HTML, and invented values, then check how the application handles each one.

### Privacy, redaction, and retention

Trace which data reaches a provider, retrieval index, memory store, and log. Explore masking, minimization, retention, and the limitations of automated redaction.

**Possible experiment:** Use synthetic personal data to inspect a request and its trace, then verify what redaction removes and misses.

### Human approval and agent UX

Design review points that show the proposed action, its scope, and its consequences. Explore preview, edit, approve, reject, and cancel behavior.

**Possible experiment:** Build a review screen for a proposed file change or mock message and test whether someone can make an informed decision.

### Red teaming and AI-assisted security testing

Create adversarial cases, reproduce candidate vulnerabilities, and verify fixes. Compare AI suggestions with static tools and evidence from a local demo.

**Possible experiment:** Review an intentionally vulnerable app, validate a finding, and add a regression case for the verified fix.

## Explore new models and interfaces

Branch into different deployment options and interaction styles once the group has a working foundation.

### Local and open-weight models

Explore running a model locally, model licenses, hardware needs, and differences from hosted APIs. Compare quality and operational effort for a defined task.

**Possible experiment:** Run a small local model and compare it with a hosted model on the same evaluation cases.

### Quantization and inference efficiency

Understand how reduced numerical precision changes model size, memory usage, speed, and potentially output quality. Connect these trade-offs to available hardware.

**Possible experiment:** Compare two quantization levels of a small model using memory, latency, and a shared quality rubric.

### Fine-tuning and LoRA

Explore when training a model for a task or style may help, how parameter-efficient methods work, and how this differs from retrieving external knowledge.

**Possible experiment:** Use a small public or synthetic dataset to compare a baseline, a prompted approach, and a small fine-tuning experiment.

### Multimodal AI and document understanding

Combine text and images for document, diagram, and screenshot tasks. Examine OCR errors, visual grounding, and answers that need evidence from the image.

**Possible experiment:** Extract information from a synthetic form and compare OCR plus an LLM with a vision-capable model.

### Voice and real-time applications

Explore speech recognition, speech generation, turn-taking, interruptions, and latency. Design interactions that recover when the system mishears a user.

**Possible experiment:** Build a small voice assistant and test interruptions, background noise, and correction of a misunderstood request.

### Browser and computer-use agents

Study agents that act through interfaces: observing a page, choosing an action, and checking the result. Explore brittle selectors, changing layouts, and constrained permissions.

**Possible experiment:** Complete a task in a local demo website, change its layout, and observe how the agent recovers.

### Synthetic data and evaluation coverage

Generate examples for training or testing while inspecting realism, diversity, and bias. Explore why model-generated cases can miss the failures real users encounter.

**Possible experiment:** Generate test cases, review them as a group, and compare their coverage with cases written independently by people.
