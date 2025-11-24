import json
import subprocess
import paramiko


def load_config(config_file):
    with open(config_file, "r") as file:
        return json.load(file)


def scan_local_directory(directory, options):
    command = f"clamscan {options} {directory}"
    subprocess.run(command, shell=True)


def scan_remote_directory(host, username, directory, options):
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(host, username=username)
    command = f"clamscan {options} {directory}"
    stdin, stdout, stderr = ssh.exec_command(command)
    print(stdout.read().decode())
    ssh.close()


def scan(config_file):
    config = load_config(config_file)
    for system in config["systems"]:
        if system["name"] == "local":
            for directory in system["directories"]:
                scan_local_directory(directory, config["clamav"]["scan_options"])
        elif system["name"] == "remote":
            for directory in system["directories"]:
                scan_remote_directory(
                    system["host"],
                    system["username"],
                    directory,
                    config["clamav"]["scan_options"],
                )


if __name__ == "__main__":
    scan("config.json")
