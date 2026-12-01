from config import load_settings
from utils import build_greeting


def main() -> None:
    print(build_greeting(load_settings().app_name))


if __name__ == "__main__":
    main()
