from __future__ import annotations

import os
from typing import Iterable, List

from dotenv import load_dotenv
from databricks.sql import connect
from databricks.sql.client import Connection
from mcp.server.fastmcp import FastMCP

def _format_markdown_table(columns: Iterable[str], rows: Iterable[Iterable[object]]) -> str:
    cols: List[str] = list(columns)
    lines = ["| " + " | ".join(cols) + " |", "| " + " | ".join(["---" for _ in cols]) + " |"]
    for r in rows:
        lines.append("| " + " | ".join([str(c) for c in r]) + " |")
    return "\n".join(lines)

# Load environment variables once
load_dotenv()
DATABRICKS_HOST = os.getenv("DATABRICKS_HOST")
DATABRICKS_TOKEN = os.getenv("DATABRICKS_TOKEN")
DATABRICKS_HTTP_PATH = os.getenv("DATABRICKS_HTTP_PATH")

# Set up the MCP server
mcp = FastMCP("databricks-connector")


def get_databricks_connection() -> Connection:
    """Create and return a Databricks SQL connection."""
    return connect(
        server_hostname=DATABRICKS_HOST,
        http_path=DATABRICKS_HTTP_PATH,
        access_token=DATABRICKS_TOKEN,
    )

@mcp.tool()
def get_schema() -> str:
    """Return a newline-separated list of tables visible to the warehouse."""
    conn = get_databricks_connection()
    cursor = conn.cursor()
    list_cursor = cursor.tables()
    try:
        tables = list_cursor.fetchall()
        rows = [
            f"Database: {getattr(t, 'TABLE_CAT', '')}, Schema: {getattr(t, 'TABLE_SCHEM', '')}, Table: {getattr(t, 'TABLE_NAME', '')}"
            for t in tables
        ]
        return "\n".join(rows) if rows else "No tables found."
    except Exception as e:
        return f"Error retrieving tables: {e}"
    finally:
        try:
            list_cursor.close()
            cursor.close()
            conn.close()
        except Exception:
            pass

@mcp.tool()
def run_sql_query(sql: str) -> str:
    """Execute an SQL statement on the Databricks SQL warehouse."""
    conn = get_databricks_connection()
    cursor = conn.cursor()
    try:
        result = cursor.execute(sql)
        if result.description:
            columns = [c[0] for c in result.description]
            rows = result.fetchall()
            if not rows:
                return "Query executed successfully. No results returned."
            return _format_markdown_table(columns, rows)
        return "Query executed successfully. No results returned."
    except Exception as e:
        return f"Error executing query: {e}"
    finally:
        try:
            cursor.close()
            conn.close()
        except Exception:
            pass

def main() -> None:
    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()