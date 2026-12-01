import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    app_name: str = "fs-api"


def load_settings() -> Settings:
    return Settings(app_name=os.environ.get("FS_API_NAME", "fs-api"))
