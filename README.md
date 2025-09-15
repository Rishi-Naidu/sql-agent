# SQL Agent

An intelligent SQL chatbot that can answer questions about database content using natural language. The agent can query SQLite databases, describe table schemas, and generate reports.

## Features

- **Natural Language Queries**: Ask questions about database content in plain English
- **SQL Generation**: Automatically generates and executes SQL queries
- **Table Schema Analysis**: Describes database structure and relationships
- **Report Generation**: Creates formatted reports from query results
- **Streamlit Interface**: User-friendly web interface for interaction
- **Multiple Tools**: SQL query execution, table description, and report writing

## Setup

### Prerequisites

- Python 3.7+
- OpenAI API Key

### Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd sqlagent
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
Create a `.env` file with your OpenAI API key:
```
OPENAI_API_KEY=your_openai_api_key_here
```

4. Initialize the database:
```bash
python data/create_db.py
```

5. Run the application:
```bash
streamlit run front-end/chat.py
```

## Usage

1. Open your browser and go to `http://localhost:8501`
2. Ask questions about the database content, such as:
   - "How many cases are there in Dallas?"
   - "Show me all pending cases"
   - "What companies are in the database?"
   - "Generate a report of completed cases"
   - "What are the different work statuses?"

## Database Schema

The sample database contains a `cases` table with the following structure:

- **Case ID**: Unique identifier
- **Region**: Geographic region (Groton, Denver, Dallas, Houston)
- **Company**: Company name (Company1, Company2, Company3)
- **Operating Area District**: Operating area designation
- **Form Name**: Type of form (New Structure Info, Inspection Report, Repair Log)
- **Facility Type**: Type of facility (Pipeline, Valve Site, Compressor Station)
- **Awareness Method**: How the case was discovered
- **Work Status**: Current status (Pending-Review, In Progress, Completed)
- **Created By**: Person who created the case
- **Structure Type**: Inside Area(IA) or Outside Area(OA)
- **Project No**: Project number
- **Created Date**: When the case was created
- **Submitted Date**: When the case was submitted
- **Assigned To**: Person assigned to the case
- **Completed By**: Person who completed the case
- **Latitude/Longitude**: Geographic coordinates

## Project Structure

```
sqlagent/
├── agent/
│   └── agent.py         # Main agent implementation
├── data/
│   ├── create_db.py    # Database initialization
│   ├── Boardwalk_Sample_Data_Generated.csv  # Sample data
│   └── db/             # Database files
├── front-end/
│   └── chat.py         # Streamlit interface
├── tools/
│   ├── sql.py          # SQL query tools
│   └── report.py       # Report generation tools
├── constants.py        # Configuration
└── README.md
```

## Available Tools

1. **SQL Query Tool**: Executes SQL queries on the database
2. **Table Description Tool**: Describes table schemas and structure
3. **Report Writing Tool**: Generates formatted reports from query results

## Technologies Used

- **LangChain**: Framework for LLM applications
- **OpenAI**: Language model for natural language processing
- **Streamlit**: Web interface
- **SQLite**: Database engine
- **Pandas**: Data manipulation

## Sample Queries

- "How many cases are pending review?"
- "Show me all cases created by Emily Davis"
- "What are the different facility types?"
- "Generate a report of all completed cases in Dallas"
- "How many cases are there per company?"

## License

This project is for educational purposes.
