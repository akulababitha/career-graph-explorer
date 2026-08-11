# Career Graph Explorer

A small web application demonstrating graph data modeling with CognoDB.

## Use case

Career decisions are relationship-heavy: a role requires skills, skills are taught by courses, companies hire for roles, and roles are connected through shared skills.

## Why a graph database?

A relational schema can store the same entities, but questions such as "which roles are connected to this role through shared skills and which courses teach those skills?" require multiple joins. A graph database expresses these traversals directly as patterns, making relationship-focused queries easier to model and explain.

## Graph model

```mermaid
graph LR
  Company -->|HIRES_FOR| Role
  Role -->|REQUIRES| Skill
  Course -->|TEACHES| Skill
  Role -->|RELATED_TO| Role
```

## Stack

- Flask
- Python
- CognoDB
- Official Neo4j Python driver
- HTML/CSS/JavaScript

## Project structure

```text
app.py
database/
  seed.py
  queries.cypher
templates/
static/
requirements.txt
```

## Setup

1. Create a CognoDB Cloud instance.
2. Copy `.env.example` to `.env`.
3. Add the CognoDB URI, username and password.
4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Seed the graph:

```bash
python database/seed.py
```

6. Run:

```bash
python app.py
```

Open `http://localhost:5000`.

## Main graph queries

The project includes:
- parameterized role-to-skill traversal
- a multi-hop Role -> Skill <- Course traversal
- shared-skill related-role discovery
- company-to-role traversal

All application queries use parameters rather than string-concatenated Cypher.

## Error handling

The application displays a user-friendly error when CognoDB is unavailable and includes a `/health` endpoint.

## Demo

Add the deployed Render URL here.

## Screenshots

Add screenshots of the home page, populated results, empty state and error state here.

## Screen recording

Add the recording link here.
