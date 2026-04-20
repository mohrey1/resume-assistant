import os
import json
from datetime import datetime
from pathlib import Path

# PDF and DOCX support
try:
    import PyPDF2
    PDF_SUPPORT = True
except ImportError:
    PDF_SUPPORT = False

try:
    from docx import Document
    DOCX_SUPPORT = True
except ImportError:
    DOCX_SUPPORT = False


# ─────────────────────────────────────────
# TOOL 1: read_file
# ─────────────────────────────────────────
def read_file(filepath: str) -> dict:
    """Read a resume file (PDF, TXT, DOCX) and return its text content."""
    try:
        path = Path(filepath)

        if not path.exists():
            return {"success": False, "error": f"File not found: {filepath}"}

        extension = path.suffix.lower()
        content = ""

        if extension == ".txt":
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()

        elif extension == ".pdf":
            if not PDF_SUPPORT:
                return {"success": False, "error": "PyPDF2 not installed"}
            with open(path, "rb") as f:
                reader = PyPDF2.PdfReader(f)
                for page in reader.pages:
                    content += page.extract_text() or ""

        elif extension == ".docx":
            if not DOCX_SUPPORT:
                return {"success": False, "error": "python-docx not installed"}
            doc = Document(path)
            content = "\n".join([para.text for para in doc.paragraphs])

        else:
            return {"success": False, "error": f"Unsupported file type: {extension}"}

        return {
            "success": True,
            "filepath": str(filepath),
            "extension": extension,
            "size_bytes": path.stat().st_size,
            "content": content
        }

    except Exception as e:
        return {"success": False, "error": str(e)}


# ─────────────────────────────────────────
# TOOL 2: list_files
# ─────────────────────────────────────────
def list_files(directory: str, extension: str = None) -> list:
    """List all files in a directory, optionally filtered by extension."""
    try:
        dir_path = Path(directory)

        if not dir_path.exists():
            return [{"success": False, "error": f"Directory not found: {directory}"}]

        files = []
        for file in dir_path.iterdir():
            if file.is_file():
                if extension is None or file.suffix.lower() == extension.lower():
                    stat = file.stat()
                    files.append({
                        "name": file.name,
                        "filepath": str(file),
                        "extension": file.suffix.lower(),
                        "size_bytes": stat.st_size,
                        "modified": datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M:%S")
                    })

        return files

    except Exception as e:
        return [{"success": False, "error": str(e)}]


# ─────────────────────────────────────────
# TOOL 3: write_file
# ─────────────────────────────────────────
def write_file(filepath: str, content: str) -> dict:
    """Write content to a file, creating directories if needed."""
    try:
        path = Path(filepath)
        path.parent.mkdir(parents=True, exist_ok=True)

        with open(path, "w", encoding="utf-8") as f:
            f.write(content)

        return {
            "success": True,
            "filepath": str(filepath),
            "size_bytes": path.stat().st_size,
            "message": f"File written successfully: {filepath}"
        }

    except Exception as e:
        return {"success": False, "error": str(e)}


# ─────────────────────────────────────────
# TOOL 4: search_in_file
# ─────────────────────────────────────────
def search_in_file(filepath: str, keyword: str) -> dict:
    """Search for a keyword in a file and return matches with surrounding context."""
    try:
        result = read_file(filepath)

        if not result["success"]:
            return result

        content = result["content"]
        lines = content.split("\n")
        matches = []

        keyword_lower = keyword.lower()

        for i, line in enumerate(lines):
            if keyword_lower in line.lower():
                # grab surrounding lines as context
                start = max(0, i - 1)
                end = min(len(lines), i + 2)
                context = "\n".join(lines[start:end])

                matches.append({
                    "line_number": i + 1,
                    "line": line.strip(),
                    "context": context.strip()
                })

        return {
            "success": True,
            "filepath": filepath,
            "keyword": keyword,
            "total_matches": len(matches),
            "matches": matches
        }

    except Exception as e:
        return {"success": False, "error": str(e)}