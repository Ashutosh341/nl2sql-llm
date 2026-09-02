# NL2SQL LLM

An intelligent Natural Language to SQL (NL2SQL) query generator powered by Local LLMs using Ollama and LangChain.

The application converts natural language questions into SQL queries using database schema awareness, SQL reasoning rules, query planning, validation, and automatic correction.

---

## Features

- Convert natural language questions into SQL queries
- Local LLM support using Ollama
- Built using LangChain
- Dynamic database schema loading
- Update database schema without changing application code
- SQL execution planning before query generation
- SQL validation layer
- Automatic SQL correction
- Persistent SQL knowledge and rules
- Detection of common SQL mistakes
- Continuous interaction until the user types `exit`

---

## Architecture

```text
User Question
      │
      ▼
SQL Requirement Analysis
      │
      ▼
SQL Execution Plan
      │
      ▼
SQL Generator (LLM)
      │
      ▼
Generated SQL
      │
      ▼
SQL Validator
      │
      ├─────────────────┐
      │                 │
      ▼                 ▼
   Valid SQL        Invalid SQL
      │                 │
      │                 ▼
      │           SQL Correction
      │                 │
      └─────────────────┘
                │
                ▼
            Final SQL
