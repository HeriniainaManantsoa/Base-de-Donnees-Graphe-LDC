from neo4j import GraphDatabase

URI = "neo4j://localhost:7687"
USERNAME = "neo4j"
PASSWORD = "manantsoa@neo4j"

driver = GraphDatabase.driver(URI,auth=(USERNAME,PASSWORD))
print ("connexion reussie!")

def create_graph(tx,name,position,team):
    query = """MERGE (p:Player {name: $name,position: $position})
               MERGE (t:Team {name: $team})
               MERGE (p)-[:PLAYS_FOR]->(t)"""
    tx.run(query,name=name,position=position,team=team)

def connect_player(tx):
    query = """MATCH (p1:Player)-[:PLAYS_FOR]->(:Team)<-[:PLAYS_FOR]-(p2:Player)
               MERGE (p1)-[:PLAYS_WITH]->(p2)"""
    tx.run(query)

with driver.session() as session:
    file = open("csv/attacking.csv","r",encoding="utf-8")
    lines = file.readlines()
    for line in lines[1:]:
        data = line.strip().split(",")
        session.execute_write(create_graph,data[1],data[3],data[2])
    file.close()
    session.execute_write(connect_player)