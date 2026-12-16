
from neo4j import GraphDatabase
from dotenv import load_dotenv
import os
import json
import re

load_dotenv()

URI = os.getenv("NEO4J_URI")
USERNAME = os.getenv("NEO4J_USERNAME")
PASSWORD = os.getenv("NEO4J_PASSWORD")


driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)

# Verify connection
driver.verify_connectivity()

print("Connected to Neo4j successfully!")

def execute_cypher(query, parameters=None):
    with driver.session() as session:
        result = session.run(
            query,
            parameters or {}
        )
        return [record.data() for record in result]

query = """
MATCH (s:Student)
RETURN s.name AS student,
       s.gpa AS gpa
ORDER BY student
"""

results = execute_cypher(query)

print("\nStudent Information:")

for student in results:
    print(student)
driver.close()
