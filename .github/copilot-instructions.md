# GitHub Copilot Instructions for Runbook AI Agent

## Project Context
This is a Retrieval-Augmented Generation (RAG) AI agent designed to help DevOps and engineering teams troubleshoot incidents by querying organizational runbooks, service READMEs, and operational documentation.

## Core Technologies
- **Language:** Python 3.11+
- **LLM Framework:** LangChain
- **Vector Database:** ChromaDB (or alternative: Pinecone, Weaviate)
- **LLM Provider:** OpenAI (GPT-4 Turbo recommended)
- **Web Framework:** FastAPI
- **Embeddings:** OpenAI text-embedding-3-small or similar

## Code Style & Conventions

### Python Style
- Follow PEP 8 guidelines
- Use type hints for all function signatures
- Prefer dataclasses or Pydantic models for structured data
- Use meaningful variable names (e.g., `service_runbook` not `sr`)
- Maximum line length: 100 characters
- Use f-strings for string formatting

### Error Handling
- Always use proper exception handling with specific exception types
- Log errors with appropriate severity levels
- Provide user-friendly error messages
- Include context in error logs (service name, query, etc.)

### Logging
- Use Python's `logging` module
- Include structured logging for production
- Log levels:
  - DEBUG: Detailed diagnostic information
  - INFO: Key operational events (queries, ingestion)
  - WARNING: Unexpected but handled situations
  - ERROR: Serious issues that need attention

### Documentation
- All classes and public methods must have docstrings
- Use Google-style docstrings
- Include usage examples for complex functions
- Document expected metadata format for runbooks

## Agent-Specific Guidelines

### Document Processing
- Chunk documents at 1000-1500 tokens for optimal retrieval
- Preserve code blocks and structured data intact
- Extract metadata from frontmatter or headers:
  - Service name
  - Owner/team
  - Contact information
  - Tags/categories
  - Last updated timestamp

### Prompt Engineering
When generating prompts for the LLM:
- Be explicit about the agent's role (DevOps troubleshooting assistant)
- Include clear instructions for citing sources
- Request structured outputs when appropriate (metrics list, steps, contacts)
- Handle "I don't know" scenarios gracefully
- Prioritize actionable advice over generic information

### Vector Search
- Default to similarity search with k=5 results
- Consider hybrid search (vector + keyword) for technical terms
- Filter by service metadata when service is mentioned in query
- Use reranking for complex queries
- Return source citations with all answers

### Query Types to Handle
1. **Diagnostic Questions:** "I see error X, what should I check?"
   - Return: metrics to monitor, log locations, relevant dashboards
   
2. **Root Cause Analysis:** "What causes error Y in service Z?"
   - Return: common causes, debugging steps, related incidents
   
3. **Contact Information:** "Who owns service X?"
   - Return: team name, on-call rotation, Slack channels, escalation path
   
4. **Procedural:** "How do I restart service X?"
   - Return: step-by-step instructions, prerequisites, rollback procedures

### API Design
- RESTful endpoints with clear naming
- Use Pydantic models for request/response validation
- Include request ID in all responses for tracing
- Support both synchronous and streaming responses
- Version your API (e.g., `/v1/query`)

### Testing Considerations
- Mock external API calls (OpenAI, vector DB)
- Include sample runbooks in test fixtures
- Test edge cases: empty results, malformed queries, missing metadata
- Validate that sources are correctly attributed
- Test conversation memory across multiple turns

## Runbook Format Assumptions

Expect runbooks to follow this general structure:
```markdown
# [Service Name]

**Owner:** [Team/Person]
**Contact:** [Slack/Email/PagerDuty]

## Common Issues

### [Issue Title]
**Symptoms:** [Observable problems]
**Metrics:** [Specific metrics to check]
**Root Causes:** [Potential causes]
**Resolution:** [Steps to resolve]
**Escalation:** [Who to contact]
```

When processing runbooks:
- Extract structured information from headers and bold fields
- Preserve the hierarchical structure
- Link related issues within the same service
- Index commands and metric names for easy retrieval

## Security & Privacy
- Never log sensitive information (tokens, credentials, PII)
- Validate all user inputs to prevent injection attacks
- Use environment variables for all secrets
- Implement rate limiting on API endpoints
- Audit log all queries with user context

## Performance Guidelines
- Cache embeddings for frequently accessed documents
- Implement pagination for large result sets
- Use async/await for I/O operations
- Monitor and optimize query latency (target: <2s for queries)
- Batch document processing during ingestion

## Common Patterns

### Initializing the Agent
```python
from agent import RunbookAgent

agent = RunbookAgent()
result = agent.query("What metrics should I check for API errors?")
print(result["answer"])
print(f"Sources: {result['sources']}")
```

### Adding New Documents
```python
from ingestion import DocumentIngester

ingester = DocumentIngester()
ingester.ingest(path="./runbooks")
```

### Filtering by Service
```python
# When querying, extract service name and use as metadata filter
results = vectorstore.similarity_search(
    query,
    filter={"service": service_name},
    k=5
)
```

## Integration Points
- **Git Repositories:** Sync runbooks from Git (webhooks or scheduled)
- **Slack/Teams:** Bot interface for asking questions
- **Monitoring Systems:** Link to Grafana/Datadog for metrics
- **Incident Management:** PagerDuty/Opsgenie integration
- **CI/CD:** Validate runbook format in PR checks

## Response Format
Always structure agent responses with:
1. Direct answer to the question
2. Specific metrics/logs to check (if applicable)
3. Potential root causes (if applicable)
4. Next steps or commands to run
5. Contact information (if available)
6. Source citations

## Code Generation Preferences
When suggesting code:
- Prefer async FastAPI endpoints
- Use dependency injection for database connections
- Include proper error handling and logging
- Add docstrings and type hints
- Include example usage in docstrings
- Follow the repository's existing patterns

## Things to Avoid
- Don't make up information not present in the runbooks
- Don't return overly generic troubleshooting advice
- Don't ignore source attribution
- Don't hardcode configuration values
- Don't expose internal implementation details in API responses
- Don't process user queries without input validation

## Helpful Context
This agent is designed to be used during high-pressure incident situations. Prioritize:
- **Accuracy:** Wrong information is worse than "I don't know"
- **Speed:** Fast response times are critical
- **Clarity:** Clear, actionable steps
- **Attribution:** Always cite sources so users can verify
- **Context:** Remember conversation history for follow-ups
