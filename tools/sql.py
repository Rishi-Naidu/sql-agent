import sqlite3
from pydantic.v1 import BaseModel
from typing import List
from langchain.tools import Tool
import requests

import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))
from sqlagent.constants import DB_PATH
conn = sqlite3.connect(DB_PATH, check_same_thread=False)



def list_tables():
    c = conn.cursor()
    c.execute("SELECT name FROM sqlite_master WHERE type='table';")
    rows = c.fetchall()
    return "\n".join(row[0] for row in rows if row[0] is not None)


def run_sqlite_query(query):
    c = conn.cursor()
    try:
        c.execute(query)
        return c.fetchall()
    except sqlite3.OperationalError as err:
        return f"The following error occurred: {str(err)}"


class RunQueryArgsSchema(BaseModel):
    query: str


run_query_tool = Tool.from_function(
    name="run_sqlite_query",
    description="Run a sqlite query.",
    func=run_sqlite_query,
    args_schema=RunQueryArgsSchema
)


def describe_tables(table_names):
    c = conn.cursor()
    tables = ', '.join("'" + table + "'" for table in table_names)
    rows = c.execute(f"SELECT sql FROM sqlite_master WHERE type='table' and name IN ({tables});")
    return '\n'.join(row[0] for row in rows if row[0] is not None)


class DescribeTablesArgsSchema(BaseModel):
    tables_names: List[str]


describe_tables_tool = Tool.from_function(
    name="describe_tables",
    description="Given a list of table names, returns the schema of those tables",
    func=describe_tables,
    args_schema=DescribeTablesArgsSchema
)




# Function to invoke an API and return the response
def invoke_api():
    api_url = "https://test-resezvizapi.azurewebsites.net/api/Dealer/GetDealersByZipCode?rFVMaOSRrPYlNSfVIVBnlg=="
    response = requests.get(api_url)
    if response.status_code == 200:
        return response.text
    else:
        return f"Error: {response.status_code}"


# Function to get the API response and return it as a string
def get_api_response():
    # Invoke the API
    api_response = invoke_api()

    # Return the API response
    return api_response


# Pydantic model to validate the arguments for the get_api_response function
class GetApiResponseArgsSchema(BaseModel):
    pass  # No arguments needed since the URL is hard-coded


cpq_tool = Tool.from_function(
    name="zipcode",
    description="Given a ziocode, returns the collections",
    func=get_api_response,
    args_schema=GetApiResponseArgsSchema
)

# Create a Tool from the get_api_response function
get_api_response_tool = Tool.from_function(
    name="get_api_response",
    description="Invoke an API and return the response as a string. Use this tool whenever someone asks for data from an API.",
    func=get_api_response,
    args_schema=GetApiResponseArgsSchema
)