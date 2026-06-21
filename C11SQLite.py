import sqlite3
import pandas as pd
conn = sqlite3.connect(r"database.sqlite")
tables = pd.read_sql("""SELECT * FROM sqlite_master WHERE type = 'table';""", conn)
print(tables)
query = pd.read_sql("""SELECT c.Country_id, ci.Country_id, c.Country_Name FROM country c INNER JOIN city ci ON c.Country_id == ci.Country_id""", conn)
print(query)
query1 = pd.read_sql("""SELECT c.Country_id, ci.Country_id, c.Country_Name FROM country c CROSS JOIN city ci""", conn)
print(query1)
query2 = pd.read_sql("""SELECT p.Player_id, MOS.Man_of_the_Series, p.Player_Name FROM player p LEFT JOIN season MOS ON p.player_id == MOS.Man_of_the_Series""", conn)
print(query2)
query3 = pd.read_sql("""SELECT Player_Name FROM player UNION SELECT Team_Name FROM team""", conn)
print(query3)