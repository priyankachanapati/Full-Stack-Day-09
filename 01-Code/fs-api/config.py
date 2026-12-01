"""Configuration for the fs-api application."""

import os
from dataclasses import dataclass

DEFAULT_APP_NAME = "fs-api"
ENV_APP_NAME = "FS_API_NAME"


@dataclass(frozen=True)
class Settings:
    """Application settings."""

    app_name: str = DEFAULT_APP_NAME


def load_settings() -> Settings:
    """Load settings from the environment, treating an empty name as unset."""
    app_name = os.getenv(ENV_APP_NAME, "") or DEFAULT_APP_NAME
    return Settings(app_name=app_name)
