import argparse
import tui.py
import scanner.py
import service.py


def main():
    parser = argparse.ArgumentParser(description="ClamAV Scanner")
    parser.add_argument("--tui", action="store_true", help="Run in TUI mode")
    parser.add_argument("--service", action="store_true", help="Run as a service")
    args = parser.parse_args()

    if args.tui:
        tui.App().run()
    elif args.service:
        config = scanner.load_config("config.json")
        service.run_service("config.json", config["service"]["interval"])
    else:
        scanner.scan("config.json")


if __name__ == "__main__":
    main()
