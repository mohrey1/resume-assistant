import os
import json
import anthropic
from fs_tools import read_file, list_files, write_file, search_in_file

# ─────────────────────────────────────────
# Define tools for Claude
# ─────────────────────────────────────────
tools = [
    {
        "name": "read_file",
        "description": "Read a resume file (PDF, TXT, DOCX) and extract its text content.",
        "input_schema": {
            "type": "object",
            "properties": {
                "filepath": {
                    "type": "string",
                    "description": "Path to the file to read"
                }
            },
            "required": ["filepath"]
        }
    },
    {
        "name": "list_files",
        "description": "List all files in a directory, optionally filtered by extension.",
        "input_schema": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Path to the directory to list files from"
                },
                "extension": {
                    "type": "string",
                    "description": "Optional file extension filter e.g. .txt .pdf .docx"
                }
            },
            "required": ["directory"]
        }
    },
    {
        "name": "write_file",
        "description": "Write content to a file. Creates directories if needed.",
        "input_schema": {
            "type": "object",
            "properties": {
                "filepath": {
                    "type": "string",
                    "description": "Path where the file should be written"
                },
                "content": {
                    "type": "string",
                    "description": "Text content to write to the file"
                }
            },
            "required": ["filepath", "content"]
        }
    },
    {
        "name": "search_in_file",
        "description": "Search for a keyword inside a file and return matching lines with context.",
        "input_schema": {
            "type": "object",
            "properties": {
                "filepath": {
                    "type": "string",
                    "description": "Path to the file to search in"
                },
                "keyword": {
                    "type": "string",
                    "description": "Keyword to search for inside the file"
                }
            },
            "required": ["filepath", "keyword"]
        }
    }
]


# ─────────────────────────────────────────
# Tool executor — runs the actual function
# ─────────────────────────────────────────
def execute_tool(tool_name: str, tool_input: dict):
    print(f"\n>>> Claude is calling tool: {tool_name}")
    print(f"    Input: {json.dumps(tool_input, indent=2)}")

    if tool_name == "read_file":
        result = read_file(**tool_input)
    elif tool_name == "list_files":
        result = list_files(**tool_input)
    elif tool_name == "write_file":
        result = write_file(**tool_input)
    elif tool_name == "search_in_file":
        result = search_in_file(**tool_input)
    else:
        result = {"error": f"Unknown tool: {tool_name}"}

    print(f"    Result: {json.dumps(result, indent=2)[:200]}...")
    return result


# ─────────────────────────────────────────
# Main assistant loop
# ─────────────────────────────────────────
def run_assistant(user_query: str):
    client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

    print(f"\n{'='*60}")
    print(f"User Query: {user_query}")
    print(f"{'='*60}")

    messages = [
        {"role": "user", "content": user_query}
    ]

    # Agentic loop — keeps running until Claude stops calling tools
    while True:
        response = client.messages.create(
            model="claude-opus-4-5",
            max_tokens=4096,
            system="You are a helpful resume analysis assistant. You have access to file system tools to read, list, write and search resume files. Always use the tools to answer user queries. Be concise and helpful.",
            tools=tools,
            messages=messages
        )

        # If Claude wants to use tools
        if response.stop_reason == "tool_use":
            # Add Claude's response to messages
            messages.append({
                "role": "assistant",
                "content": response.content
            })

            # Execute each tool Claude requested
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    result = execute_tool(block.name, block.input)
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": json.dumps(result)
                    })

            # Send tool results back to Claude
            messages.append({
                "role": "user",
                "content": tool_results
            })

        # If Claude is done, print final response
        elif response.stop_reason == "end_turn":
            final_response = ""
            for block in response.content:
                if hasattr(block, "text"):
                    final_response += block.text

            print(f"\n{'='*60}")
            print("Assistant Response:")
            print(f"{'='*60}")
            print(final_response)
            return final_response

	
# ─────────────────────────────────────────
# Demo queries
# ─────────────────────────────────────────
if __name__ == "__main__":
    print("\n🤖 Resume Assistant Ready!")
    print("Type your query and press Enter. Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ["exit", "quit", "q"]:
            print("Goodbye!")
            break
        if user_input == "":
            continue
        run_assistant(user_input)