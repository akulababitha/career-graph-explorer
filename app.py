import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()

app = Flask(__name__)

URI = os.getenv("COGNODB_URI")
USERNAME = os.getenv("COGNODB_USERNAME", "cognodb")
PASSWORD = os.getenv("COGNODB_PASSWORD")

driver = None
if URI and PASSWORD:
    try:
        driver = GraphDatabase.driver(URI, auth=(USERNAME, PASSWORD))
    except Exception:
        driver = None

def query_graph(role):
    if driver is None:
        raise RuntimeError("Database configuration is missing.")

    cypher = """
    MATCH (r:Role {name: $role})
    OPTIONAL MATCH (r)-[:REQUIRES]->(s:Skill)
    WITH r, collect(DISTINCT s.name) AS skills
    OPTIONAL MATCH (r)-[:REQUIRES]->(shared:Skill)<-[:REQUIRES]-(related:Role)
    WHERE related IS NULL OR related.name <> r.name
    WITH r, skills, collect(DISTINCT related.name) AS related_roles
    OPTIONAL MATCH (r)-[:REQUIRES]->(s2:Skill)<-[:TEACHES]-(c:Course)
    WITH r, skills, related_roles, collect(DISTINCT c.name) AS courses
    OPTIONAL MATCH (company:Company)-[:HIRES_FOR]->(r)
    RETURN r.name AS role,
           skills,
           related_roles,
           courses,
           collect(DISTINCT company.name) AS companies
    """

    with driver.session() as session:
        record = session.run(cypher, role=role).single()
        if not record:
            return None
        return dict(record)

@app.route("/")
def index():
    roles = []
    if driver:
        try:
            with driver.session() as session:
                result = session.run("MATCH (r:Role) RETURN r.name AS name ORDER BY name")
                roles = [r["name"] for r in result]
        except Exception:
            pass
    return render_template("index.html", roles=roles)

@app.route("/api/explore")
def explore():
    role = request.args.get("role", "").strip()
    if not role:
        return jsonify({"error": "Please select a role."}), 400
    try:
        data = query_graph(role)
        if not data:
            return jsonify({"error": "No career path found for this role.", "empty": True}), 404
        return jsonify(data)
    except Exception as exc:
        app.logger.exception("Graph query failed")
        return jsonify({"error": "Unable to connect to the career graph right now."}), 503

@app.route("/health")
def health():
    try:
        if driver:
            driver.verify_connectivity()
            return jsonify({"status": "ok"})
        return jsonify({"status": "database_not_configured"}), 503
    except Exception:
        return jsonify({"status": "database_unavailable"}), 503

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=True)
