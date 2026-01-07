import sqlite3
from contextlib import contextmanager

@contextmanager
def get_db(path):
    conn = sqlite3.connect(path)
    try:
        yield conn
    finally:
        conn.commit()
        conn.close()

def create_tables_from_schema(conn, schema_file=None):
    import os
    if schema_file is None:
        # Look for schema.sql in both root and the src directory
        possible = [
            os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'schema.sql'),
            os.path.join(os.path.dirname(__file__), 'schema.sql'),
            os.path.abspath(os.path.join(os.path.dirname(__file__), '../schema.sql'))
        ]
        for path in possible:
            if os.path.isfile(path):
                schema_file = path
                break
        else:
            raise FileNotFoundError('schema.sql not found in root or src directory')
    with open(schema_file, 'r') as f:
        sql = f.read()
    curs = conn.cursor()
    curs.executescript(sql)
