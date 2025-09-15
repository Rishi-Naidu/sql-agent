from pydantic.v1 import BaseModel
from langchain.tools import Tool
from sqlagent.constants import DATA_DIRECTORY
import os

def write_report(content):
    report_path = os.path.join(DATA_DIRECTORY, "reports", "report.txt")
    os.makedirs(os.path.dirname(report_path), exist_ok=True)
    with open(report_path, "w") as f:
        f.write(content)
    return "Report written successfully"

class WriteReportArgsSchema(BaseModel):
    content: str

write_report_tool = Tool.from_function(
    name="write_report",
    description="Write content to a report file",
    func=write_report,
    args_schema=WriteReportArgsSchema
) 