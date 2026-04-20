# Resume Assistant — LLM File Tools

An AI-powered resume analysis tool using Claude API with function calling.

## Setup

1. Clone the repo and navigate to the folder
2. Create virtual environment:
   python3 -m venv venv
   source venv/bin/activate
3. Install dependencies:
   pip install -r requirements.txt
4. Set your Anthropic API key:
   export ANTHROPIC_API_KEY="your-key-here"

## Run

python3 llm_file_assistant.py

## Project Structure

- fs_tools.py — 4 file system tools (read, list, write, search)
- llm_file_assistant.py — Claude API integration with tool calling
- resumes/ — Sample resume files
- requirements.txt — Dependencies
- README.md — This file

## Example Queries

- "List all resumes in the resumes folder"
- "Find resumes mentioning Python experience"
- "Create a summary file for resume_john_doe.txt"

## Tools

| Tool | Description |
|------|-------------|
| read_file | Reads PDF, TXT, DOCX files |
| list_files | Lists files in a directory |
| write_file | Writes content to a file |
| search_in_file | Searches keyword with context |
