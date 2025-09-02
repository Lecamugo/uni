import os
import sys
import subprocess


def create_postgres_db():
    print("Creating PostgreSQL database for SaludPeluda...")

    try:
        # Run migrations using Django's manage.py
        print("Running migrations...")
        subprocess.run([sys.executable, "manage.py", "migrate"], check=True)

        print("Database setup completed successfully!")
        print("\nIf you need to migrate data from SQLite to PostgreSQL, run:")
        print(f"{sys.executable} manage.py migrate_to_postgres")

    except Exception as e:
        print(f"Error: {e}")
        return False

    return True


if __name__ == "__main__":
    create_postgres_db()
