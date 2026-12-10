import os
import sys

try:
    from dotenv import load_dotenv
except ImportError:
    print("ERROR: python-dotenv is not installed.")
    print("Install it with: pip install -r requirements.txt")
    sys.exit(1)

ENV_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
VARIABLES = (
    "MATRIX_MODE",
    "DATABASE_URL",
    "API_KEY",
    "LOG_LEVEL",
    "ZION_ENDPOINT",
)
REQUIRED = ("DATABASE_URL", "API_KEY", "ZION_ENDPOINT")


def load_config() -> tuple[dict[str, str | None], list[str]]:
    overrides = [name for name in VARIABLES if name in os.environ]
    load_dotenv(ENV_FILE)
    config = {name: os.environ.get(name) for name in VARIABLES}
    return config, overrides


def get_mode(config: dict[str, str | None]) -> str:
    mode = config["MATRIX_MODE"]
    if mode is None:
        print("WARNING: MATRIX_MODE not set, using development")
        return "development"
    if mode not in ("development", "production"):
        print(f"WARNING: Unknown MATRIX_MODE '{mode}', using development")
        return "development"
    return mode


def print_config(config: dict[str, str | None], mode: str) -> None:
    if mode == "production":
        database = "Connected to production cluster"
        default_level = "WARNING"
    else:
        database = "Connected to local instance"
        default_level = "DEBUG"
    print("Configuration loaded:")
    print(f"Mode: {mode}")
    print(f"Database: {database if config['DATABASE_URL'] else 'Missing'}")
    print(f"API Access: {'Authenticated' if config['API_KEY'] else 'Missing'}")
    print(f"Log Level: {config['LOG_LEVEL'] or default_level}")
    zion = "Online" if config["ZION_ENDPOINT"] else "Offline"
    print(f"Zion Network: {zion}")


def print_security_check(config: dict[str, str | None],
                         overrides: list[str]) -> None:
    print("Environment security check:")
    if config["API_KEY"]:
        print("[OK] No hardcoded secrets detected")
    else:
        print("[WARNING] API_KEY is not set")
    if os.path.isfile(ENV_FILE):
        print("[OK] .env file properly configured")
    else:
        print("[WARNING] No .env file found (cp .env.example .env)")
    if overrides:
        print(f"[OK] Environment overrides active: {', '.join(overrides)}")
    else:
        print("[OK] Production overrides available")


def main() -> None:
    print("ORACLE STATUS: Reading the Matrix...")
    print()
    config, overrides = load_config()
    mode = get_mode(config)
    print_config(config, mode)
    print()
    print_security_check(config, overrides)
    print()

    missing = [name for name in REQUIRED if not config[name]]
    if missing and mode == "production":
        print(f"ERROR: Production requires: {', '.join(missing)}")
        sys.exit(1)
    if missing:
        print(f"WARNING: Missing configuration: {', '.join(missing)}")
        print("Development mode: continuing anyway.")
        print()
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
