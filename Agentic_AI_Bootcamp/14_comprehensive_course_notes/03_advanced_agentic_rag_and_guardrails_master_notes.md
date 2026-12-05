# Advanced Agentic RAG, Vectorless Search & LLM Guardrails - Master Technical Notes

---

## 1. Evolution of Retrieval-Augmented Generation (RAG)

```
┌─────────────────────────────────────────────────────────────┐
│ 1. Traditional RAG:  Query -> Vector Search -> One-Shot LLM │
├─────────────────────────────────────────────────────────────┤
│ 2. Agentic RAG:      Query -> Rewriting -> Multi-Step Search│
│                      -> Relevance Grading -> Synthesis      │
├─────────────────────────────────────────────────────────────┤
│ 3. Corrective RAG:   Local DB -> Document Grader            │
│                      -> [Fallback to Web Search] -> Answer  │
├─────────────────────────────────────────────────────────────┤
│ 4. Adaptive RAG:     Classifier -> Route (Direct LLM /      │
│                      Vector DB / Web) -> Self-RAG Halluc.   │
├─────────────────────────────────────────────────────────────┤
│ 5. Vectorless RAG:   Hierarchical Tree Index (PageIndex)    │
│                      -> Chapter -> Page -> Exact Citation   │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Advanced RAG Architectures

### 2.1 Agentic RAG
Unlike passive retrieval pipelines, Agentic RAG treats information retrieval as a multi-step reasoning problem. The agent:
1. Re-writes the user query into optimized keyword search terms.
2. Formulates multiple sub-queries against distinct indexes.
3. Grades retrieved documents for semantic completeness.
4. Generates answers strictly grounded in retrieved evidence.

---

### 2.2 Corrective RAG (CRAG)
CRAG incorporates an active **Document Grader** after local retrieval:
- **Case 1 (Correct / Relevant)**: Proceeds directly to answer generation.
- **Case 2 (Incorrect / Irrelevant)**: Triggers an automated query rewriter and fetches real-time external knowledge via Tavily or DuckDuckGo.
- **Case 3 (Ambiguous)**: Combines local vector passages with filtered web search results.

---

### 2.3 Adaptive RAG & Self-RAG
Adaptive RAG dynamically routes queries based on semantic complexity:
- **Trivial / Conversational**: Handled directly by the LLM without external retrieval (saves latency and cost).
- **Domain Proprietary**: Routed to internal Vector Stores (ChromaDB / FAISS).
- **Current Events / Real-Time**: Routed to Web Search endpoints.
- **Self-RAG Grading**: The generated response is verified against retrieved chunks to ensure zero factual hallucination.

---

### 2.4 Vectorless RAG (PageIndex Architecture)
Vectorless RAG avoids dense embedding drift and high index costs by organizing enterprise corpora into a **Hierarchical Document Index (PageIndex)**:
- **Root Level**: Table of Contents & Chapter Overviews.
- **Section Level**: Page Summaries and Entity Catalogs.
- **Page Level**: Exact Paragraph Content & Data Tables.

The Agent navigates this tree hierarchically, retrieving exact pages with deterministic citations.

---

## 3. Enterprise LLM Guardrails & Gateways

```
   Raw User Input
        │
        ▼
   ┌──────────────────────────────────────────────────────────┐
   │ 1. INPUT GUARDRAILS                                      │
   │    - Prompt Injection & Jailbreak Heuristics             │
   │    - PII Redaction (SSN, Emails, Credit Cards)           │
   │    - Toxicity & Harm Screening                           │
   └───────────────┬──────────────────────────────────────────┘
                   │ (If Safe)
                   ▼
   ┌──────────────────────────────────────────────────────────┐
   │ 2. ENTERPRISE LLM GATEWAY                                │
   │    - Semantic Request Caching                            │
   │    - Dynamic Provider Failover (Primary -> Secondary)    │
   │    - Rate Limiting & Token Budgeting                     │
   └───────────────┬──────────────────────────────────────────┘
                   │
                   ▼
   ┌──────────────────────────────────────────────────────────┐
   │ 3. OUTPUT GUARDRAILS                                     │
   │    - Pydantic Schema Validation                          │
   │    - Confidential Data / Secret Filter                   │
   │    - Factual Grounding Verification                      │
   └───────────────┬──────────────────────────────────────────┘
                   │
                   ▼
       Safe, Grounded Output to User
```

### Key Gateway Engineering Rules:
1. **Never Depend on a Single Provider**: Always configure automatic failover from high-throughput low-cost providers (e.g. Groq) to frontier fallback models (e.g. OpenAI/Anthropic).
2. **Deterministic Pre-LLM Filters**: Strip PII using compiled regex before tokens leave the corporate VPC.
3. **Structured Output Enforcement**: Always parse LLM completions into Pydantic models to guarantee downstream type safety.
