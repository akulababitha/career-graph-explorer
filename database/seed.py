import os
from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()

uri = os.getenv("COGNODB_URI")
username = os.getenv("COGNODB_USERNAME", "cognodb")
password = os.getenv("COGNODB_PASSWORD")

if not uri or not password:
    raise SystemExit("Set COGNODB_URI and COGNODB_PASSWORD in .env first.")

driver = GraphDatabase.driver(uri, auth=(username, password))

companies = ["Accenture", "Deloitte", "TCS", "Infosys", "Microsoft"]
roles = {
    "Python Developer": ["Python", "SQL", "Flask", "Git", "REST APIs"],
    "Backend Developer": ["Python", "SQL", "Flask", "REST APIs", "Docker"],
    "Data Analyst": ["Python", "SQL", "Pandas", "Power BI"],
    "Data Engineer": ["Python", "SQL", "Docker", "AWS"],
    "Cloud Engineer": ["AWS", "Docker", "Linux", "Python"],
    "ML Engineer": ["Python", "SQL", "Machine Learning", "Docker"]
}
courses = {
    "Python": "Python Advanced",
    "SQL": "SQL Fundamentals",
    "Flask": "Flask REST APIs",
    "Git": "Git & GitHub Essentials",
    "REST APIs": "REST API Design",
    "Docker": "Docker Fundamentals",
    "Pandas": "Data Analysis with Pandas",
    "Power BI": "Power BI Dashboarding",
    "AWS": "AWS Cloud Fundamentals",
    "Linux": "Linux for Developers",
    "Machine Learning": "Machine Learning Foundations"
}

def seed(tx):
    tx.run("MATCH (n) DETACH DELETE n")

    for company in companies:
        tx.run("CREATE (:Company {name: $name})", name=company)

    for role, skills in roles.items():
        tx.run("CREATE (:Role {name: $name})", name=role)
        for skill in skills:
            tx.run("MERGE (:Skill {name: $skill})", skill=skill)

    for skill, course in courses.items():
        tx.run("MERGE (c:Course {name: $course})", course=course)
        tx.run("""
            MATCH (c:Course {name:$course}), (s:Skill {name:$skill})
            MERGE (c)-[:TEACHES]->(s)
        """, course=course, skill=skill)

    for role, skills in roles.items():
        for skill in skills:
            tx.run("""
                MATCH (r:Role {name:$role}), (s:Skill {name:$skill})
                MERGE (r)-[:REQUIRES]->(s)
            """, role=role, skill=skill)

    for company in companies:
        assigned = {
            "Accenture": ["Python Developer", "Cloud Engineer"],
            "Deloitte": ["Data Analyst", "Python Developer"],
            "TCS": ["Backend Developer", "Data Engineer"],
            "Infosys": ["Backend Developer", "Data Analyst"],
            "Microsoft": ["Cloud Engineer", "ML Engineer"]
        }[company]
        for role in assigned:
            tx.run("""
                MATCH (c:Company {name:$company}), (r:Role {name:$role})
                MERGE (c)-[:HIRES_FOR]->(r)
            """, company=company, role=role)

    # Explicit related-role relationships add a second graph dimension.
    related_pairs = [
        ("Python Developer", "Backend Developer"),
        ("Data Analyst", "Data Engineer"),
        ("Data Engineer", "Cloud Engineer"),
        ("ML Engineer", "Data Engineer")
    ]
    for a, b in related_pairs:
        tx.run("""
            MATCH (a:Role {name:$a}), (b:Role {name:$b})
            MERGE (a)-[:RELATED_TO]->(b)
            MERGE (b)-[:RELATED_TO]->(a)
        """, a=a, b=b)

with driver.session() as session:
    seed(session)

driver.close()
print("Seed completed successfully.")
