## Month 1 summary (December 2026)

### What I built
- Built a RAG chatbot (FastAPI + Chroma + Gemini) that answers HR questions from internal documents.
- Built an HR agent that uses a dedicated tool to retrieve employee leave balances.
- Containerized the application with Docker and deployed it to a Kubernetes test cluster.

### What I attacked
- Tested prompt injection, system prompt extraction and RAG poisoning against the chatbot.
- Found and fixed an IDOR in the agent's tool: any user could read another employee's data.
- Performed a full security audit of the HR API: 8 findings, including 2 critical.

### What I fixed
- Hardened the Dockerfile: non-root user, no hardcoded secrets, lightweight base image.
- Retested the fixes and verified that they held against the tested attacks.

### Key lesson
- Security cannot rely on prompt instructions alone: it must be enforced at every level,
  including the application, data sources, access controls and infrastructure.

### Architecture
![System diagram](schema.jpg)