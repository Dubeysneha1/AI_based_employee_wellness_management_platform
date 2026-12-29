from logging.config import fileConfig
from sqlalchemy import engine_from_config
from sqlalchemy import pool
from alembic import context

# This is the Alembic Config object, which provides access to values within the .ini file
config = context.config

# Interpret the config file for Python logging
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# --- OUR CUSTOM IMPORTS ---
from backend.app.core.config import settings
from backend.app.db.base import Base
from backend.app.models.user import User 

# Force Alembic to use our secure database URL from the .env file
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)

# Tell Alembic to look at our models to generate tables
target_metadata = Base.metadata