#!/usr/bin/env python3
"""
Mago MCP Server
A Model Context Protocol server for PHP linting, formatting, and analysis using Mago.
"""

import asyncio
import json
from typing import Any

from mcp.server.models import InitializationOptions
from mcp.server import NotificationOptions, Server
from mcp.server.stdio import stdio_server
from mcp.types import (
    Resource,
    Tool,
    TextContent,
    ImageContent,
    EmbeddedResource,
    LoggingLevel,
)
import mcp.types as types

from .utils import (
    mago_lint,
    mago_format,
    mago_analyze,
)

# Server instance
server = Server("mago")


@server.list_resources()
async def handle_list_resources() -> list[Resource]:
    """List available resources."""
    return [
        Resource(
            uri="mago://docs",
            name="Mago Documentation",
            description="Documentation for the Mago MCP server",
            mimeType="text/plain",
        )
    ]


@server.read_resource()
async def handle_read_resource(uri: Any) -> str:
    """Read a resource by URI."""
    if str(uri) == "mago://docs":
        return """
# Mago MCP Server

Available tools:
- mago_lint: Run mago lint on PHP files to detect code issues
- mago_format: Format PHP code with mago
- mago_analyze: Run static analysis with mago

Use these tools for PHP code quality and formatting.
"""
    raise ValueError(f"Unknown resource: {uri}")


@server.list_tools()
async def handle_list_tools() -> list[Tool]:
    """List available tools."""
    return [
        Tool(
            name="mago_lint",
            description="Run mago lint on PHP files to detect code issues and style violations",
            inputSchema={
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Path to the PHP file or directory to lint",
                    },
                    "fix": {
                        "type": "boolean",
                        "description": "Attempt to automatically fix issues",
                        "default": False,
                    },
                },
                "required": ["path"],
            },
        ),
        Tool(
            name="mago_format",
            description="Format PHP code with mago to follow code style conventions",
            inputSchema={
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Path to the PHP file to format",
                    },
                    "check": {
                        "type": "boolean",
                        "description": "Check if files need formatting without modifying them",
                        "default": False,
                    },
                    "diff": {
                        "type": "boolean",
                        "description": "Show the differences that would be made",
                        "default": False,
                    },
                },
                "required": ["path"],
            },
        ),
        Tool(
            name="mago_analyze",
            description="Run static analysis with mago to detect potential bugs and issues",
            inputSchema={
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Path to the PHP file or directory to analyze",
                    },
                },
                "required": ["path"],
            },
        ),
    ]


@server.call_tool()
async def handle_call_tool(
    name: str, arguments: dict | None
) -> list[types.TextContent | types.ImageContent | types.EmbeddedResource]:
    """Handle tool calls."""
    if arguments is None:
        arguments = {}

    try:
        if name == "mago_lint":
            path = arguments.get("path", "")
            fix = arguments.get("fix", False)
            
            if not path:
                raise ValueError("path is required for mago_lint")
            
            result = mago_lint(path, fix=fix)
            return [
                TextContent(
                    type="text",
                    text=result,
                )
            ]

        elif name == "mago_format":
            path = arguments.get("path", "")
            check = arguments.get("check", False)
            diff = arguments.get("diff", False)
            
            if not path:
                raise ValueError("path is required for mago_format")
            
            result = mago_format(path, check=check, diff=diff)
            return [
                TextContent(
                    type="text",
                    text=result,
                )
            ]

        elif name == "mago_analyze":
            path = arguments.get("path", "")
            
            if not path:
                raise ValueError("path is required for mago_analyze")
            
            result = mago_analyze(path)
            return [
                TextContent(
                    type="text",
                    text=result,
                )
            ]

        else:
            raise ValueError(f"Unknown tool: {name}")

    except Exception as e:
        return [
            TextContent(
                type="text",
                text=json.dumps(
                    {"error": str(e), "tool": name}, indent=2
                ),
            )
        ]


async def main():
    """Run the MCP server."""
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="mago",
                server_version="1.0.0",
                capabilities=server.get_capabilities(
                    notification_options=NotificationOptions(),
                    experimental_capabilities={},
                ),
            ),
        )


if __name__ == "__main__":
    asyncio.run(main())