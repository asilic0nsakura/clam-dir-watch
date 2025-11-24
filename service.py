from os import time
import scanner.py


def run_service(config_file, interval):
    while True:
        scanner.scan(config_file)
        time.sleep(interval)


if __name__ == "__main__":
    config = scanner.load_config("config.json")
    if config["service"]["enabled"]:
        run_service("config.json", config["service"]["interval"])
