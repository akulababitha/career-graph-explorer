# Career Graph Explorer

Career Graph Explorer is a graph-based web application that helps users
explore career paths through roles, skills, learning resources, and
companies.

The application uses Flask, Python, CognoDB, and the Neo4j Python Driver.

## Live Demo

https://career-graph-explorer.onrender.com

## GitHub Repository

https://github.com/akulababitha/career-graph-explorer

## Features

- Select a career role
- View required skills
- Discover related career roles
- Find learning resources
- View companies connected to a role
- Query career relationships using Cypher
- Use CognoDB as the graph database
- Run the application locally or on Render

## Why a Graph Database?

Career information contains many relationships between different entities.

For example:

- A Role requires a Skill
- A Course teaches a Skill
- A Company hires for a Role
- Different Roles can share the same Skills

A graph database is suitable because these relationships are central to the
application.

Instead of treating relationships as separate tables, the graph directly
represents connections between roles, skills, courses, and companies.

This makes relationship-based queries such as finding related roles through
shared skills natural and easy to express using Cypher.

## Data Model

The main nodes are:

- Role
- Skill
- Course
- Company

The main relationships are:
```text
(Role)-[:REQUIRES]->(Skill)

(Course)-[:TEACHES]->(Skill)

(Company)-[:HIRES_FOR]->(Role)
```

## Graph Structure

The graph connects career roles with the skills they require, the courses
that teach those skills, and the companies associated with those roles.

For example:

```text
Python Developer
       |
   REQUIRES
       |
       v
     Python
       ^
       |
    TEACHES
       |
       |
Python Advanced Course
```

Related roles are discovered through shared skills:

```text
Python Developer
       |
   REQUIRES
       |
       v
     Python
       ^
   REQUIRES
       |
       |
Data Engineer
```

This structure allows the application to perform graph-based queries such as:

- Find the skills required for a selected role.
- Find courses that teach the required skills.
- Find related roles through shared skills.
- Find companies associated with the selected role.

## Main Cypher Queries

The application uses parameterized Cypher queries through the official
Neo4j Python driver.

### 1. Skills Required for a Role

```cypher
MATCH (r:Role {name: $role})-[:REQUIRES]->(s:Skill)
RETURN s.name AS skill
ORDER BY skill;
```

This query finds the skills required by the selected role.

### 2. Learning Resources Through Skills

```cypher
MATCH (r:Role {name: $role})
-[:REQUIRES]->(s:Skill)
<-[:TEACHES]-(c:Course)
RETURN s.name AS skill, c.name AS course
ORDER BY skill;
```

This performs a multi-hop traversal:

```text
Role → Skill ← Course
```

It finds courses that teach skills required for the selected role.

### 3. Related Roles Through Shared Skills

```cypher
MATCH (r:Role {name: $role})
-[:REQUIRES]->(s:Skill)
<-[:REQUIRES]-(related:Role)
WHERE related.name <> r.name
RETURN related.name AS role,
collect(s.name) AS sharedSkills
ORDER BY size(sharedSkills) DESC;
```

This finds other roles that share skills with the selected role.

The results are ordered by the number of shared skills.

### 4. Companies Hiring for a Role

```cypher
MATCH (c:Company)-[:HIRES_FOR]->(r:Role {name: $role})
RETURN c.name AS company
ORDER BY company;
```

This finds companies associated with the selected role.

## Parameterized Database Access

Database credentials are loaded from environment variables:

```text
COGNODB_URI
COGNODB_USERNAME
COGNODB_PASSWORD
```

The application uses the official Neo4j Python driver:

```python
from neo4j import GraphDatabase
```

The selected role is passed to Cypher as a parameter:

```python
session.run(cypher, role=role)
```

This avoids directly concatenating user input into Cypher queries.

## Error Handling

The application handles database connectivity and query failures gracefully.

If the graph database is unavailable, the API returns an appropriate error
response instead of exposing database credentials or internal connection
details.

The application also provides a health-check endpoint:

```text
/health
```

## Application Flow

```text
User selects a career role
          ↓
Flask receives the request
          ↓
Parameterized Cypher query
          ↓
CognoDB graph database
          ↓
Skills / Related Roles / Courses / Companies
          ↓
Results displayed in the web interface
```

## Project Structure

```text
career-graph-explorer/
│
├── database/
│   ├── queries.cypher
│   └── seed.py
│
├── screenshots/
│   ├── python-developer1.png
│   ├── python-developer2.png
│   ├── data-engineer1.png
│   └── data-engineer2.png
│
├── static/
│   ├── script.js
│   └── style.css
│
├── templates/
│   └── index.html
│
├── .env.example
├── .gitignore
├── .python-version
├── app.py
├── README.md
├── render.yaml
└── requirements.txt
```

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/akulababitha/career-graph-explorer.git
cd career-graph-explorer
```

### 2. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
```

Activate it:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a local `.env` file:

```env
COGNODB_URI=your_cognodb_uri
COGNODB_USERNAME=your_username
COGNODB_PASSWORD=your_password
```

Do not commit the real `.env` file to GitHub.

### 5. Seed the database

```powershell
.\venv\Scripts\python.exe database\seed.py
```

Expected output:

```text
Seed completed successfully.
```

### 6. Run the application

```powershell
.\venv\Scripts\python.exe app.py
```

Open:

http://127.0.0.1:5000

## Deployment

The application is deployed on Render.

Live application:

https://career-graph-explorer.onrender.com

The production service uses:

```text
Build Command:
pip install -r requirements.txt

Start Command:
gunicorn app:app
```

CognoDB credentials are configured as environment variables in Render.

## Screenshots

### Python Developer

![Python Developer](screenshots/python-developer-top.png)

![Python Developer Results](screenshots/python-developer-results.png)

### Data Engineer

![Data Engineer](screenshots/data-engineer-top.png)

![Data Engineer Results](screenshots/data-engineer-results.png)

## Testing

The application has been tested locally and on the deployed Render service.

Tested functionality includes:

- Career role selection
- Python Developer exploration
- Data Engineer exploration
- Required skills retrieval
- Related role discovery
- Learning resource retrieval
- Company retrieval
- CognoDB graph queries
- API request handling
- Database connectivity
- Production deployment

## Security

- Database credentials are stored in environment variables.
- The real `.env` file is excluded from Git.
- Database passwords are not stored in source code.
- Parameterized Cypher queries are used for user-selected roles.

## Technology Stack

- Python
- Flask
- CognoDB
- Neo4j Python Driver
- Cypher
- HTML
- CSS
- JavaScript
- Gunicorn
- Render

## Author

Babitha

## License

This project was created as an assessment project.
