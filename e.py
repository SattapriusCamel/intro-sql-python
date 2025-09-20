import sqlite3
import pandas as pd
db = 'database.sqlite'
conn = sqlite3.connect(db)

print('Open database successfully')

tables = pd.read_sql("""SELECT * FROM sqlite_master WHERE type='table'""", conn)

tables