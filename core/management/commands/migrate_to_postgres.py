"""
A management command to migrate data from SQLite to PostgreSQL.
"""

from django.core.management.base import BaseCommand
import subprocess
import os
import shutil
from django.conf import settings


class Command(BaseCommand):
    help = "Migrates data from SQLite to PostgreSQL"

    def add_arguments(self, parser):
        parser.add_argument(
            "--skip-dump",
            action="store_true",
            help="Skip dumping data from SQLite (use existing dump file)",
        )

    def handle(self, *args, **options):
        dump_file = os.path.join(settings.BASE_DIR, "data_dump.json")
        backup_settings = os.path.join(
            settings.BASE_DIR, "salud_peluda", "settings.py.bak"
        )

        # Make backup of current settings
        self.stdout.write(self.style.WARNING("Creating backup of settings.py..."))
        shutil.copy(
            os.path.join(settings.BASE_DIR, "salud_peluda", "settings.py"),
            backup_settings,
        )

        if not options["skip_dump"]:
            # Temporarily switch to SQLite in settings.py
            self._switch_to_sqlite()

            # Dump data from SQLite
            self.stdout.write(self.style.WARNING("Dumping data from SQLite..."))
            subprocess.run(
                ["python", "manage.py", "dumpdata", "--indent", "4", "-o", dump_file]
            )

            # Switch back to PostgreSQL
            self._restore_settings(backup_settings)

        # Load data into PostgreSQL
        self.stdout.write(self.style.WARNING("Loading data into PostgreSQL..."))
        subprocess.run(["python", "manage.py", "loaddata", dump_file])

        # Cleanup
        if os.path.exists(backup_settings):
            os.remove(backup_settings)

        self.stdout.write(self.style.SUCCESS("Migration completed successfully!"))

    def _switch_to_sqlite(self):
        """Temporarily switch database to SQLite"""
        settings_path = os.path.join(settings.BASE_DIR, "salud_peluda", "settings.py")
        with open(settings_path, "r") as f:
            content = f.read()

        # Replace PostgreSQL settings with SQLite settings
        sqlite_settings = """DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}"""
        # Simple replacement - in production, use more robust method
        with open(settings_path, "w") as f:
            f.write(
                content.replace(
                    content.split("DATABASES = {")[1].split("}")[0],
                    sqlite_settings.split("DATABASES = {")[1].split("}")[0],
                )
            )

    def _restore_settings(self, backup_path):
        """Restore original settings from backup"""
        shutil.copy(
            backup_path, os.path.join(settings.BASE_DIR, "salud_peluda", "settings.py")
        )
