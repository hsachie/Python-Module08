import importlib
import importlib.metadata
import sys

PACKAGES = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
    "matplotlib": "Visualization ready",
}
OUTPUT_FILE = "matrix_analysis.png"


def check_dependencies() -> list[str]:
    print("Checking dependencies:")
    missing: list[str] = []
    for name, message in PACKAGES.items():
        try:
            version = importlib.metadata.version(name)
            print(f"[OK] {name} ({version}) - {message}")
        except importlib.metadata.PackageNotFoundError:
            print(f"[MISSING] {name} - not installed")
            missing.append(name)
    return missing


def show_package_manager() -> None:
    pandas_info = importlib.metadata.distribution("pandas")
    installer = pandas_info.read_text("INSTALLER") or ""
    if installer.startswith("Poetry"):
        print("Package manager: Poetry")
        print("Uses pyproject.toml, exact versions locked in poetry.lock")
    else:
        print("Package manager: pip")
        print("Uses requirements.txt, versions not locked")


def show_install_instructions(missing: list[str]) -> None:
    print()
    print(f"ERROR: Missing dependencies: {', '.join(missing)}")
    print()
    print("Install with pip:")
    print("  pip install -r requirements.txt")
    print()
    print("Install with Poetry:")
    print("  poetry install")
    print("  poetry run python loading.py")


def analyze() -> None:
    np = importlib.import_module("numpy")
    pd = importlib.import_module("pandas")
    matplotlib = importlib.import_module("matplotlib")
    matplotlib.use("Agg")
    plt = importlib.import_module("matplotlib.pyplot")

    print("Analyzing Matrix data...")
    print("Processing 1000 data points...")
    rng = np.random.default_rng()
    data = pd.DataFrame({"signal": rng.normal(0, 1, 1000).cumsum()})

    print("Generating visualization...")
    plt.plot(data["signal"])
    plt.title("Matrix Data")
    plt.savefig(OUTPUT_FILE)

    print()
    print("Analysis complete!")
    print(f"Results saved to: {OUTPUT_FILE}")


def main() -> None:
    print("LOADING STATUS: Loading programs...")
    print()
    missing = check_dependencies()
    if missing:
        show_install_instructions(missing)
        sys.exit(1)
    print()
    show_package_manager()
    print()
    try:
        analyze()
    except Exception as error:
        print(f"ERROR: Analysis failed: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
