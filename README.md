# Databricks MCP Server

A Model Context Protocol (MCP) server that provides tools for interacting with Databricks SQL warehouses. This server enables MCP clients to query Databricks databases, retrieve schema information, and execute SQL queries directly from compatible applications.

## Features

- **Schema Discovery**: List all visible tables in the connected Databricks warehouse
- **SQL Query Execution**: Run arbitrary SQL queries against the Databricks SQL warehouse
- **Markdown Table Formatting**: Results are automatically formatted as readable Markdown tables
- **Environment-Based Configuration**: Secure configuration through environment variables

## Project Structure

```
databricksmcp/
├── mcp_server.py          # Main MCP server implementation
├── scripts/
│   ├── databricks-mcp.cmd  # Windows startup script
│   └── databricks-mcp.sh   # Unix/Linux startup script
├── .env                    # Environment configuration (not committed)
├── .venv/                  # Python virtual environment (not committed)
└── README.md              # This file
```

## Prerequisites

- Python 3.8 or higher
- Access to a Databricks workspace with SQL warehouse
- Databricks Personal Access Token (PAT)
- MCP-compatible client (e.g., Claude Desktop, VS Code with MCP extension)

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd databricksmcp
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv .venv
   ```

3. **Activate virtual environment**:
   - Windows:
     ```cmd
     .venv\Scripts\activate
     ```
   - Unix/Linux:
     ```bash
     source .venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install databricks-sql-connector python-dotenv mcp
   ```

## Configuration

1. **Create `.env` file** in the project root:
   ```bash
   cp .env.example .env  # If example exists, otherwise create manually
   ```

2. **Configure environment variables** in `.env`:
   ```env
   DATABRICKS_HOST=your-workspace.cloud.databricks.com
   DATABRICKS_TOKEN=your-personal-access-token-here
   DATABRICKS_HTTP_PATH=/sql/1.0/warehouses/your-warehouse-id
   ```

   - `DATABRICKS_HOST`: Your Databricks workspace hostname
   - `DATABRICKS_TOKEN`: Personal Access Token from Databricks
   - `DATABRICKS_HTTP_PATH`: SQL warehouse HTTP path (found in warehouse settings)

## Usage

### Running the Server

#### Using Startup Scripts

**Windows**:
```cmd
scripts\databricks-mcp.cmd
```

**Unix/Linux**:
```bash
chmod +x scripts/databricks-mcp.sh
./scripts/databricks-mcp.sh
```

#### Manual Execution

1. Activate virtual environment
2. Run the server:
   ```bash
   python mcp_server.py
   ```

The server will start and communicate via stdio, ready for MCP client integration.

### Integrating with MCP Client

#### Claude Desktop

1. Open Claude Desktop configuration
2. Add the server configuration:

   **Windows**:
   ```json
   {
     "mcpServers": {
       "databricks": {
         "command": "cmd",
         "args": ["/c", "C:\\path\\to\\databricksmcp\\scripts\\databricks-mcp.cmd"],
         "env": {
           "DATABRICKS_HOST": "your-workspace.cloud.databricks.com",
           "DATABRICKS_TOKEN": "your-personal-access-token-here",
           "DATABRICKS_HTTP_PATH": "/sql/1.0/warehouses/your-warehouse-id"
         }
       }
     }
   }
   ```

   **macOS/Linux**:
   ```json
   {
     "mcpServers": {
       "databricks": {
         "command": "/path/to/databricksmcp/scripts/databricks-mcp.sh",
         "cwd": "/path/to/databricksmcp",
         "env": {
            "DATABRICKS_HOST": "your-workspace.cloud.databricks.com",
            "DATABRICKS_TOKEN": "your-personal-access-token-here",
            "DATABRICKS_HTTP_PATH": "/sql/1.0/warehouses/your-warehouse-id"
         }
       }
     }
   }
   ```

#### VS Code (with MCP extension)

1. Install VS Code MCP extension
2. Configure server in settings:
   ```json
   {
     "mcpServers": {
       "databricks": {
         "command": "cmd",
         "args": ["/c", "C:\\path\\to\\databricksmcp\\scripts\\databricks-mcp.cmd"],
         "args": [],
         "env": {
           "DATABRICKS_HOST": "your-workspace.cloud.databricks.com",
           "DATABRICKS_TOKEN": "your-personal-access-token-here",
           "DATABRICKS_HTTP_PATH": "/sql/1.0/warehouses/your-warehouse-id"
         }
       }
     }
   }
   ```

### Available Tools

#### `get_schema`
Returns a newline-separated list of tables visible to the warehouse.

**Example usage in MCP client**:
```
List all tables in my Databricks warehouse
```

#### `run_sql_query`
Executes an SQL statement on the Databricks SQL warehouse.

**Parameters**:
- `sql` (string): The SQL query to execute

**Example usage in MCP client**:
```
Run this SQL: SELECT * FROM my_table LIMIT 10
```

Results are returned as formatted Markdown tables for easy reading.

## File Details

### `mcp_server.py`
The main server file containing:
- FastMCP server setup
- Databricks SQL connection management
- Tool implementations for schema discovery and query execution
- Markdown table formatting utilities

### `scripts/databricks-mcp.cmd`
Windows batch script that:
- Sets up environment paths
- Prefers virtual environment Python
- Falls back to system Python if venv not found
- Runs the MCP server

### `scripts/databricks-mcp.sh`
Unix/Linux shell script that:
- Sets up environment paths
- Prefers virtual environment Python
- Falls back to system Python3 or Python
- Runs the MCP server

### `.env`
Environment configuration file containing:
- `DATABRICKS_HOST`: Workspace Hostname
- `DATABRICKS_TOKEN`: Access token
- `DATABRICKS_HTTP_PATH`: Warehouse path

**Security Note**: Never commit `.env` to version control. Add it to `.gitignore`.

### `.venv/`
Python virtual environment directory containing:
- Isolated Python installation
- Project dependencies
- Should not be committed to version control

## Dependencies

- `databricks-sql-connector`: For Databricks SQL warehouse connections
- `python-dotenv`: For loading environment variables from `.env`
- `mcp`: Model Context Protocol framework

## Troubleshooting

### Connection Issues
- Verify `.env` values are correct
- Ensure Databricks token has appropriate permissions
- Check warehouse is running and accessible

### Python Environment Issues
- Ensure virtual environment is activated
- Verify dependencies are installed: `pip list`
- Check Python version: `python --version`

### MCP Client Issues
- Confirm server is running before starting MCP client
- Check MCP client logs for connection errors
- Verify server path in client configuration

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make changes
4. Test thoroughly
5. Submit pull request

## License

Protected by MIT License.

## Support

For issues or questions:
- Check the troubleshooting section
- Review Databricks documentation
- Open an issue in the repository