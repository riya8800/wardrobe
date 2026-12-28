#   Loads two tools from the SQLAlchemy package you installed:
#   - create_engine builds the object that connects to a database.
#   - text wraps a raw SQL string so SQLAlchemy knows to send it as-is.
from sqlalchemy import create_engine, text, event

DATABASE_URL = "sqlite:///./wardrobe.db"

engine = create_engine(DATABASE_URL)

@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    dbapi_connection.execute("PRAGMA foreign_keys=ON")

if __name__=="__main__":
    with engine.connect() as conn:
          result = conn.execute(text("SELECT 'connected!'"))
          print(result.scalar())

# from sqlalchemy import create_engine, text
#   Loads two tools from the SQLAlchemy package you installed:
#   - create_engine builds the object that connects to a database.
#   - text wraps a raw SQL string so SQLAlchemy knows to send it as-is.
  
#   DATABASE_URL = "sqlite:///./wardrobe.db"
#   A plain string variable. Python convention: names in ALL_CAPS are constants, values you set once and don't change.
#   - sqlite:// says which kind of database.
#   - /./wardrobe.db says where it is: a file called wardrobe.db in the folder you run the command from.
  
#   engine = create_engine(DATABASE_URL)
#   Creates the engine, the app's single gateway to the database. It doesn't connect yet; it just knows how to connect when asked. You create one engine for the whole app.

#   if __name__ == "__main__":
#   Every Python file has a hidden variable called __name__:
#   - If you run the file directly (python -m app.db.session), __name__ equals "__main__", so the block below runs.
#   - If another file imports it (from app.db.session import engine), __name__ equals "app.db.session", so the block is skipped.
  
#   So this is test code that only runs when you ask for it. Later, when other files import engine, they won't print "connected!" every time.

#       with engine.connect() as conn:
#   - engine.connect() opens a real connection. This is the moment wardrobe.db gets created if it doesn't exist yet.
#   - with ... as conn: is a context manager. It puts the connection in conn and closes it automatically when the indented block ends, even if an error happens inside. Without with, you'd
#     have to remember to call conn.close() yourself. 

#           result = conn.execute(text("SELECT 'connected!'"))
#   Sends a SQL query to the database. SELECT 'connected!' is the simplest possible query: it reads no table, it just returns that text back. That's enough to prove the connection works.


