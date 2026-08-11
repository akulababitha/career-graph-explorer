// 1. Skills required for a role
MATCH (r:Role {name: $role})-[:REQUIRES]->(s:Skill)
RETURN s.name AS skill
ORDER BY skill;

// 2. Required multi-hop query: Role -> Skill <- Course
MATCH (r:Role {name: $role})
      -[:REQUIRES]->(s:Skill)
      <-[:TEACHES]-(c:Course)
RETURN s.name AS skill, c.name AS course
ORDER BY skill;

// 3. Graph-style related-role discovery through shared skills
MATCH (r:Role {name: $role})
      -[:REQUIRES]->(s:Skill)
      <-[:REQUIRES]-(related:Role)
WHERE related.name <> r.name
RETURN related.name AS role,
       collect(s.name) AS sharedSkills
ORDER BY size(sharedSkills) DESC;

// 4. Companies hiring for a selected role
MATCH (c:Company)-[:HIRES_FOR]->(r:Role {name: $role})
RETURN c.name AS company
ORDER BY company;
