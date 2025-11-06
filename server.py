from fastapi import FastAPI, Request
from fastapi_mcp import FastApiMCP
from mcp.server.fastmcp import FastMCP
import uvicorn
import sqlite3
import argparse

# app = FastAPI()
# mcp = FastApiMCP(app)
# mcp.mount_http()

mcp = FastMCP("mcp-nlp-demo")

# mcp = FastMCP('mcp-nlp-demo')
# mcp = FastApiMCP('mcp-nlp-demo')

def init_db():      
    conn = sqlite3.connect('demo.db')
    cursor = conn.cursor()

    cursor.execute(
        '''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            profession TEXT NOT NULL
        )
        '''
    )
    conn.commit()
    return conn, cursor
    # conn.close()

# @mcp.tool()
def add_data(query: str) -> bool:
    """ Add new data to the database using a SQL INSERT query."""
    conn, cursor = init_db()
    try:
        cursor.execute(query)
        conn.commit()
        return True
    except Exception as e:
        print(f"Error adding data: {e}")
        return False
    finally:
        conn.close()

@mcp.tool()
def get_data(query: str="SELECT * FROM users")-> list:
    """"Fetch data from the database using SQL query"""
    conn, cursor = init_db()
    try: 
        cursor.execute(query)
        response = cursor.fetchall()
        return response
    except Exception as e:
        print(f"Error fetching data: {e}")
        return []
    finally:
        conn.close()

if __name__ == "__main__":
    print("🚀Starting server... ")
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--server_type", type=str, default="sse", choices=["sse", "stdio"]
    )
    args = parser.parse_args()
    mcp.run(args.server_type)