#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script to create PostgreSQL database and migrate data.
"""
import os
import subprocess
import sys


def setup_postgres():
    print("Setting up PostgreSQL database for SaludPeluda...")

    try:
        # Check if PostgreSQL is installed and accessible
        import psycopg2
        from psycopg2 import sql

        # Connect to PostgreSQL default database
        conn = psycopg2.connect(
            dbname="postgres",
            user="postgres",
            password="postgres",  # Update this with your actual PostgreSQL password
            host="localhost",
            port="5432",
        )
        conn.autocommit = True
        cursor = conn.cursor()

        # Create database if it doesn't exist
        try:
            cursor.execute("CREATE DATABASE salud_peluda")
            print("Database 'salud_peluda' created successfully!")
        except psycopg2.errors.DuplicateDatabase:
            print("Database 'salud_peluda' already exists.")

        cursor.close()
        conn.close()

        # Run Django migrations
        print("\nRunning migrations...")
        subprocess.run([sys.executable, "manage.py", "migrate"], check=True)

        print("\nDatabase setup completed successfully!")
        print("\nIf you need to migrate data from SQLite to PostgreSQL, run:")
        print(f"{sys.executable} manage.py dumpdata > data_dump.json")
        print("After switching to PostgreSQL in settings.py:")
        print(f"{sys.executable} manage.py loaddata data_dump.json")

    except Exception as e:
        print(f"Error setting up database: {e}")
        return False

    return True


if __name__ == "__main__":
    setup_postgres()
