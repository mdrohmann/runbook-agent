# Runbook AI Agent - TODO

## Project Overview
Build an AI agent that can answer questions about service runbooks, READMEs, and operational documentation to help with incident response and troubleshooting. The agent will expose its capabilities via the Model Context Protocol (MCP) server interface.

## Phase 1: Core Infrastructure ✓
- [ ] Project setup and dependencies
  - [ ] Install MCP SDK (`mcp` package)
  - [ ] Install LangChain and vector database dependencies
  - [ ] Set up Python environment (3.11+)
- [ ] Configuration management
  - [ ] Environment variables setup
  - [ ] MCP server configuration

## Phase 2: Document Processing
- [ ] Document ingestion system
  - [ ] Load runbooks and README files from directory structure
  - [ ] Support multiple formats (Markdown, plain text, potentially YAML)
  - [ ] Extract metadata (service name, owners, tags)
  - [ ] Text chunking for optimal retrieval
- [ ] Vector database setup
  - [ ] Initialize ChromaDB or similar vector store
  - [ ] Create embeddings for document chunks
  - [ ] Implement efficient indexing strategy
  - [ ] Add metadata filtering capabilities

## Phase 3: AI Agent Implementation
- [ ] RAG (Retrieval Augmented Generation) system
  - [ ] Implement similarity search
  - [ ] Context retrieval from vector store
  - [ ] LLM integration (OpenAI GPT-4 or similar)
  - [ ] Prompt engineering for runbook queries
- [ ] Agent capabilities
  - [ ] Answer "what metrics to check" questions
  - [ ] Identify potential root causes for errors
  - [ ] Find service owners and contact information
  - [ ] Suggest troubleshooting steps
  - [ ] Cite sources from runbooks

## Phase 4: MCP Server Implementation
- [ ] MCP Server setup
  - [ ] Implement MCP server with stdio transport
  - [ ] Define server metadata (name, version)
  - [ ] Server initialization and lifecycle management
- [ ] MCP Tools
  - [ ] `query_runbooks` - Ask questions about services and runbooks
  - [ ] `search_runbooks` - Direct similarity search for documentation
  - [ ] `list_services` - Get all known services from ingested runbooks
  - [ ] `get_service_info` - Get detailed info about a specific service
  - [ ] `find_contacts` - Find owner and on-call contacts for a service
  - [ ] `ingest_documents` - Update the knowledge base with new/updated runbooks
- [ ] MCP Resources
  - [ ] Expose runbook documents as resources with URIs
  - [ ] Support resource templates for service-specific runbooks
  - [ ] Enable reading runbook content via resource URIs
- [ ] MCP Prompts
  - [ ] `troubleshoot` - Structured prompt for incident troubleshooting
  - [ ] `diagnose_error` - Prompt for error diagnosis with service context
  - [ ] `find_metrics` - Prompt for identifying relevant metrics
  - [ ] `escalation_path` - Prompt for finding who to contact
- [ ] Input validation and error handling
  - [ ] Validate all tool arguments
  - [ ] Return proper MCP error responses
  - [ ] Handle missing data gracefully

## Phase 5: Features & Enhancements
- [ ] Advanced features
  - [ ] Conversation memory (follow-up questions)
  - [ ] Multi-turn dialogue support
  - [ ] Service-specific context filtering
  - [ ] Confidence scores for answers
  - [ ] "I don't know" responses when uncertain
- [ ] Search improvements
  - [ ] Hybrid search (vector + keyword)
  - [ ] Reranking of results
  - [ ] Query expansion and reformulation
  - [ ] Handle typos and abbreviations

## Phase 6: Integration & Operations
- [ ] MCP Client Integration
  - [ ] Test with Claude Desktop
  - [ ] Test with other MCP clients
  - [ ] Document MCP configuration for clients
- [ ] Deployment
  - [ ] Package as MCP server
  - [ ] Create installation script
  - [ ] Docker containerization (optional)
  - [ ] Distribution via npm/PyPI (optional)
- [ ] Monitoring & observability
  - [ ] Logging (structured logs)
  - [ ] Metrics (query latency, accuracy)
  - [ ] MCP request/response logging
  - [ ] Usage analytics
- [ ] Documentation sync
  - [ ] Automated ingestion from Git repositories
  - [ ] Webhook support for real-time updates
  - [ ] Scheduled re-indexing
  - [ ] Version tracking for runbooks

## Phase 7: Testing & Quality
- [ ] Unit tests
  - [ ] Document processing tests
  - [ ] Vector store operations
  - [ ] MCP tool implementations
  - [ ] MCP resource handlers
- [ ] Integration tests
  - [ ] End-to-end query flow via MCP
  - [ ] Ingestion pipeline
  - [ ] MCP protocol compliance
- [ ] Evaluation
  - [ ] Test question dataset
  - [ ] Answer quality metrics
  - [ ] Retrieval accuracy
  - [ ] Response time benchmarks
  - [ ] MCP client compatibility testing

## Phase 8: Documentation
- [ ] User documentation
  - [ ] Setup guide
  - [ ] MCP client configuration (Claude Desktop, etc.)
  - [ ] Tool usage examples
  - [ ] Runbook formatting guidelines
- [ ] Developer documentation
  - [ ] Architecture overview
  - [ ] MCP server implementation details
  - [ ] Contributing guide
  - [ ] Adding new tools and prompts

## Example Runbook Structure
Document the expected format for runbooks:
```markdown
# Service Name

**Service Owner:** Team Name (@slack-channel)
**On-Call:** PagerDuty rotation link

## Overview
Brief service description

## Common Issues
### Issue: High Error Rate
**Symptoms:** 
- Error log pattern
- Affected endpoints

**Metrics to Check:**
- error_rate_5xx
- request_latency_p99

**Root Causes:**
- Database connection pool exhaustion
- Downstream service timeout

**Resolution Steps:**
1. Check database connections
2. Review downstream service health
3. Scale service if needed

**Contacts:**
- Primary: @team-lead
- Escalation: @engineering-manager
```

## Technical Decisions to Make
- [ ] Choose vector database (ChromaDB vs Pinecone vs Weaviate)
- [ ] Select LLM provider and model
- [ ] Define chunking strategy
- [ ] Decide on metadata schema
- [ ] Define MCP resource URI scheme
- [ ] Design tool argument schemas
- [ ] Define success metrics

## Security & Access Control
- [ ] API authentication
- [ ] Rate limiting
- [ ] Audit logging
- [ ] Sensitive data handling
- [ ] Access control for different service documentation

## Future Enhancements
- [ ] Advanced MCP features
  - [ ] Sampling support for iterative troubleshooting
  - [ ] Progress notifications for long-running operations
  - [ ] Logging integration for debugging
- [ ] Additional integrations
  - [ ] Slack/Teams bot (using MCP as backend)
  - [ ] Automated runbook generation from incidents
  - [ ] Integration with monitoring systems (Datadog, Prometheus)
  - [ ] Integration with incident management (PagerDuty, Opsgenie)
- [ ] Intelligence improvements
  - [ ] Learning from incident outcomes
  - [ ] Multi-language support
  - [ ] Graph-based service dependency mapping
  - [ ] Automatic runbook quality assessment
