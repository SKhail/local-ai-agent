import psycopg


# Connect to the default postgres database
conn = psycopg.connect(
 dbname="postgres",
 user="saidkhail",
 password="",
 host="localhost",
 port="5433",
 autocommit=True
)
# Check if 'ai_memory_db' exists; if not, create it
with conn.cursor() as cur:
 cur.execute("SELECT 1 FROM pg_database WHERE datname = 'ai_memory_db';")
 if not cur.fetchone():
     cur.execute("CREATE DATABASE ai_memory_db;")
     print("Succesfully created 'ai_memory_db'! ")

  # Connect directly to your new 'ai_memory_db' for tables & data
with psycopg.connect(
    dbname="ai_memory_db",
    user="saidkhail",
    password="",
    host="localhost",
    port="5433"
) as conn:
    with conn.cursor() as cur:
        # Create a new table called messages
        cur.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                message_id SERIAL PRIMARY KEY,
                role TEXT NOT NULL,
                content TEXT NOT NULL 
            );
        """)
        print("Successfully created 'messages' table!")

        cur.execute("INSERT INTO messages (role, content) VALUES (%s, %s);", ("user", "Hi!"))
        cur.execute("SELECT * FROM messages;")

        cur.execute("""
            CREATE TABLE IF NOT EXISTS conversations (
            conversation_id SERIAL PRIMARY KEY
        );
           
        """)
        print("Successfully created 'conversations' table!")
        cur.execute("SELECT * FROM conversations;")
        print(cur.fetchall())
        cur.execute("""
            ALTER TABLE messages
            ADD COLUMN conversation_id INT,
            ADD CONSTRAINT fk_messages_conversations       
                FOREIGN KEY (conversation_id)
                REFERENCES conversations(conversation_id)
            """)
        



 



