# Runbook AI Agent MCP Server

An AI-powered Model Context Protocol (MCP) server that helps DevOps and engineering teams troubleshoot incidents by querying organizational runbooks, service READMEs, and operational documentation.

## Features

- **Intelligent Q&A**: Ask questions about services and get answers based on your runbooks
- **Metric Guidance**: Get recommendations on which metrics to monitor for specific issues
- **Root Cause Analysis**: Identify potential causes for errors and problems
- **Contact Lookup**: Find service owners and on-call contacts quickly
- **Semantic Search**: Find relevant documentation even when using different terminology

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd runbook-agent
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   ```

4. **Prepare your runbooks**
   - Create a `runbooks/` directory
   - Add your service runbooks in Markdown or text format
   - Organize by service (e.g., `runbooks/api-gateway/README.md`)

## Usage

### As an MCP Server

Add to your MCP client configuration (e.g., Claude Desktop):

```json
{
  "mcpServers": {
    "runbook-agent": {
      "command": "python",
      "args": ["/path/to/runbook-agent/server.py"]
    }
  }
}
```

### Available Tools

- **query_runbooks**: Ask questions about services and documentation
- **search_runbooks**: Direct similarity search across runbooks
- **list_services**: Get all known services
- **find_contacts**: Find owner and contact information
- **ingest_documents**: Update the knowledge base with new runbooks

## Runbook Format

For best results, structure your runbooks like this:

```markdown
# Service Name

**Service Owner:** Team Name (@slack-channel)
**On-Call:** PagerDuty link

## Common Issues

### Issue: High Error Rate
**Symptoms:** 
- Error patterns in logs
- Affected endpoints

**Metrics to Check:**
- error_rate_5xx
- request_latency_p99

**Root Causes:**
- Database connection issues
- Downstream service timeout

**Resolution:**
1. Check database connections
2. Review service health
3. Scale if needed

**Contacts:**
- Primary: @team-lead
- Escalation: @manager
```

## Configuration

See `.env.example` for available configuration options:

- `OPENAI_API_KEY`: Your OpenAI API key (required)
- `RUNBOOKS_PATH`: Path to runbooks directory (default: `./runbooks`)
- `CHROMA_DB_PATH`: Vector database storage path (default: `./chroma_db`)
- `LLM_MODEL`: OpenAI model to use (default: `gpt-4-turbo-preview`)

## Development Status

🚧 **Phase 1: Core Infrastructure** - ✅ Complete
- [x] Project setup and dependencies
- [x] Configuration management
- [x] MCP server scaffold

🚧 **Phase 2: Document Processing** - In Progress
- [ ] Document ingestion system
- [ ] Vector database setup

## License

MIT
