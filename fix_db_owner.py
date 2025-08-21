import psycopg

# !!! Schimbă cu parola REALĂ a userului POSTGRES (superuser)
PG_PASS = "PAROLA_POSTGRES"


def exec_sql(db: str, sql: str) -> None:
    """Execută SQL ca postgres pe DB-ul specificat."""
    dsn = f"postgresql://postgres:{PG_PASS}@localhost:5432/{db}"
    with psycopg.connect(dsn) as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
        conn.commit()


# 1) Creează userul mdmi dacă lipsește
exec_sql("postgres", (
    """
    DO $$
    BEGIN
      IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname='mdmi') THEN
        CREATE USER mdmi WITH PASSWORD 'irinuk1989';
      END IF;
    END $$;
    """
))

# 2) Închide conexiunile și setează owner pe DB mdmi; dacă nu există, o creează
exec_sql("postgres", (
    "SELECT pg_terminate_backend(pid) FROM pg_stat_activity "
    "WHERE datname='mdmi' AND pid <> pg_backend_pid();"
))
try:
    exec_sql("postgres", "ALTER DATABASE mdmi OWNER TO mdmi;")
except Exception as e:
    print("ALTER DATABASE a eșuat, creez DB mdmi ca owner mdmi:", e)
    exec_sql("postgres", "CREATE DATABASE mdmi OWNER mdmi;")


def exec_mdmi(sql: str) -> None:
    dsn = f"postgresql://postgres:{PG_PASS}@localhost:5432/mdmi"
    with psycopg.connect(dsn) as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
        conn.commit()

# 3) Drepturi + ownership pe schema public
exec_mdmi("ALTER SCHEMA public OWNER TO mdmi;")
exec_mdmi("GRANT ALL PRIVILEGES ON DATABASE mdmi TO mdmi;")
exec_mdmi("GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO mdmi;")
exec_mdmi("GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO mdmi;")
exec_mdmi("GRANT ALL PRIVILEGES ON ALL FUNCTIONS IN SCHEMA public TO mdmi;")
exec_mdmi("ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES, SEQUENCES, FUNCTIONS TO mdmi;")

print("DONE")
