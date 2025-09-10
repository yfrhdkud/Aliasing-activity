import sqlite3 as sql
import pandas as pd
import numpy as np
from datetime import *

database = "database.sqlite"

conn =  sql.connect(database)

tables = pd.read_sql(
    """SELECT * FROM sqlite_master WHERE type = 'table';""",
    conn
)

match_details = pd.read_sql(
    """
    SELECT Season_Id, Match_Id,
    v.Venue_Name,c.City_Name, t.Team_Name AS Winner FROM Match 
    INNER JOIN Venue AS v ON match.Venue_Id == v.Venue_Id
    INNER JOIN City AS c ON v.City_Id == c.City_Id
    INNER JOIN Team AS t ON match.Match_Winner == t.Team_Id;
    """,conn
)

print(match_details)

