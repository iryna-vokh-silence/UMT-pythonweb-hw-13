import os
import sys
sys.path.insert(0, os.path.abspath("../.."))

# Mock heavy dependencies so Sphinx can import modules without a running DB.
from unittest.mock import MagicMock

MOCK_MODULES = [
    "sqlalchemy", "sqlalchemy.orm", "sqlalchemy.ext.declarative",
    "fastapi", "fastapi.middleware.cors", "fastapi.security",
    "pydantic", "pydantic_settings", "pydantic.networks",
    "jose", "bcrypt", "cloudinary", "cloudinary.uploader",
    "fastapi_mail", "slowapi", "slowapi.util", "slowapi.errors",
    "redis", "redis.asyncio",
    "psycopg2",
]
for mod in MOCK_MODULES:
    sys.modules[mod] = MagicMock()

project = "Contacts API"
author = "Student"
release = "1.0"

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx_autodoc_typehints",
]

html_theme = "alabaster"
