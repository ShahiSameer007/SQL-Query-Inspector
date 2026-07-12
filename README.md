# 🐔 SQL Query Inspector

A lightweight SQL Query Inspector built using **Python**, **Streamlit**, and **MySQL**. The application reviews SQL queries using a set of rule-based checks and provides observations about their characteristics and potential performance.

---

## Features

- Detects SQL query type
- Reviews common SQL patterns
- Classifies queries as:
  - 🟢 Excellent
  - 🔵 Good
  - 🟡 Slow
  - 🔴 Risky
- Stores analysis history in MySQL
- View previous analyses
- Secure database credentials using `.env`

---

## Technologies Used

- Python
- Streamlit
- MySQL
- MySQL Connector
- python-dotenv

---

## Project Structure

```
SQL-Query-Inspector/
│
├── app.py
├── query_analyzer.py
├── database.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
│
└── sql/
    └── schema.sql
```

---

## Installation

### Clone the repository

```bash
git clone <repository-url>
cd SQL-Query-Inspector
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file in the project root.

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=sql_query_inspector
```

---

## Database Setup

Open MySQL Workbench and execute:

```
sql/schema.sql
```

---

## Run the Application

```bash
streamlit run app.py
```

---

## Example Queries

### Excellent

```sql
SELECT name, salary
FROM employees
WHERE department = 'HR'
LIMIT 10;
```

### Slow

```sql
SELECT *
FROM employees
ORDER BY salary DESC;
```

### Risky

```sql
DELETE FROM employees;
```

---

## Future Improvements

- Query statistics dashboard
- Export analysis history
- Additional SQL review rules
- Support for more SQL statements
- Improved UI styling

---

## Author

**Sameer Shahi**