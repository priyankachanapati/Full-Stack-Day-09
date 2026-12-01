from config import load_settings
from utils import build_greeting


def main() -> None:
    settings = load_settings()
    print(build_greeting(settings.app_name))


if __name__ == "__main__":
    main()
