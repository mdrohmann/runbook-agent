"""Runbook Agent MCP Server

An MCP server that provides access to organizational runbooks and service documentation
to help with incident troubleshooting and operational questions.
"""
import asyncio
import logging
from typing import Any, Sequence

from mcp.server import Server
from mcp.types import (
    Tool,
    TextContent,
    ImageContent,
    EmbeddedResource,
)
import mcp.server.stdio

from config import settings

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize MCP server
app = Server(settings.server_name)


@app.list_tools()
async def list_tools() -> list[Tool]:
    """List available MCP tools."""
    return [
        Tool(
            name="query_runbooks",
            description=(
                "Ask questions about services, runbooks, and operational documentation. "
                "This tool uses RAG to find relevant information and provide answers about "
                "metrics to monitor, troubleshooting steps, root causes, and more."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "question": {
                        "type": "string",
                        "description": "The question to ask about services or runbooks"
                    },
                    "service": {
                        "type": "string",
                        "description": "Optional: specific service name to filter results"
                    }
                },
                "required": ["question"]
            }
        ),
        Tool(
            name="search_runbooks",
            description=(
                "Direct similarity search across all runbook documentation. "
                "Returns relevant document chunks without LLM processing."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Search query"
                    },
                    "k": {
                        "type": "number",
                        "description": "Number of results to return (default: 5)"
                    }
                },
                "required": ["query"]
            }
        ),
        Tool(
            name="list_services",
            description="Get a list of all known services from ingested runbooks.",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="find_contacts",
            description=(
                "Find owner and on-call contact information for a specific service."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "service": {
                        "type": "string",
                        "description": "Service name to find contacts for"
                    }
                },
                "required": ["service"]
            }
        ),
        Tool(
            name="ingest_documents",
            description=(
                "Ingest or re-ingest runbooks and documentation into the knowledge base. "
                "Use this to update the vector database with new or modified documentation."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Path to runbooks directory (optional, uses default if not specified)"
                    }
                },
                "required": []
            }
        ),
    ]


@app.call_tool()
async def call_tool(name: str, arguments: Any) -> Sequence[TextContent | ImageContent | EmbeddedResource]:
    """Handle tool calls."""
    logger.info(f"Tool called: {name} with arguments: {arguments}")
    
    try:
        if name == "query_runbooks":
            # TODO: Implement RAG query
            question = arguments.get("question")
            service = arguments.get("service")
            
            return [
                TextContent(
                    type="text",
                    text=f"Query functionality not yet implemented.\nQuestion: {question}\nService: {service}"
                )
            ]
        
        elif name == "search_runbooks":
            # TODO: Implement vector search
            query = arguments.get("query")
            k = arguments.get("k", 5)
            
            return [
                TextContent(
                    type="text",
                    text=f"Search functionality not yet implemented.\nQuery: {query}\nK: {k}"
                )
            ]
        
        elif name == "list_services":
            # TODO: Implement service listing
            return [
                TextContent(
                    type="text",
                    text="Service listing not yet implemented."
                )
            ]
        
        elif name == "find_contacts":
            # TODO: Implement contact finding
            service = arguments.get("service")
            return [
                TextContent(
                    type="text",
                    text=f"Contact finding not yet implemented.\nService: {service}"
                )
            ]
        
        elif name == "ingest_documents":
            # TODO: Implement document ingestion
            path = arguments.get("path")
            return [
                TextContent(
                    type="text",
                    text=f"Document ingestion not yet implemented.\nPath: {path or 'default'}"
                )
            ]
        
        else:
            return [
                TextContent(
                    type="text",
                    text=f"Unknown tool: {name}"
                )
            ]
    
    except Exception as e:
        logger.error(f"Error in tool {name}: {e}", exc_info=True)
        return [
            TextContent(
                type="text",
                text=f"Error executing tool: {str(e)}"
            )
        ]


async def main():
    """Run the MCP server."""
    logger.info(f"Starting {settings.server_name} v{settings.server_version}")
    logger.info(f"Runbooks path: {settings.runbooks_path}")
    logger.info(f"Vector DB path: {settings.chroma_db_path}")
    
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())
