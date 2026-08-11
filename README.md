# Career Graph Explorer

A graph-based career exploration application built with Flask, Python, and CognoDB.

## Live Demo

https://career-graph-explorer.onrender.com

## GitHub

https://github.com/akulababitha/career-graph-explorer

## Features

- Explore career roles
- View required skills
- Discover related roles
- Find learning resources
- Explore companies connected to roles
- Query graph relationships using CognoDB

## Tech Stack

- Python
- Flask
- CognoDB
- Neo4j Python Driver
- HTML
- CSS
- JavaScript

## How It Works

Users select a career role and the application queries the CognoDB graph to retrieve connected skills, related roles, learning resources, and companies.

## Local Setup

Create a `.env` file containing:

COGNODB_URI=your_cognodb_uri
COGNODB_USERNAME=your_username
COGNODB_PASSWORD=your_password

Install dependencies:

pip install -r requirements.txt

Run:

python app.py