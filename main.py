import argparse
import threading
import subprocess
from pathlib import Path
from typing import List

BASE_DIR = Path(__file__).resolve().parent
LOG_DIR = BASE_DIR / "logs"
LOG_FILE = LOG_DIR / "logs.txt"

LOG_DIR.mkdir(exist_ok=True)

def log_print(*args, **kwargs):
    """Print message to console and append it to the log file."""
    print(*args, **kwargs)
    message = " ".join(str(a) for a in args)
    with LOG_FILE.open("a", encoding="utf-8") as f:
        f.write(message + ("" if message.endswith("\n") else "\n"))

def run_subprocess(command: List[str]):
    """Run subprocess and log its output line by line."""
    process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    for line in process.stdout:
        log_print(line.rstrip())
    process.wait()


def runbotserver():
    run_subprocess(["python", str(BASE_DIR / "bot.py")])

def runwebserver():
    run_subprocess(["python", str(BASE_DIR / "manage.py"), "runserver"])

def makemigrations():
    run_subprocess(["python", str(BASE_DIR / "manage.py"), "makemigrations"])

def migrate():
    run_subprocess(["python", str(BASE_DIR / "manage.py"), "migrate"])

mess_help = '''
Available commands:
    runserver
    runbotserver
    runwebserver
    makemigrations
    migrate
    clearlogs
    help
'''
mess_error = '''
Command error:
    Unknown command: '{command}'
    Usage command 'help' to view available commands
'''

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('command', type=str)
    command = parser.parse_args().command

    if command == 'runserver':
        thread1 = threading.Thread(target=runbotserver)
        thread2 = threading.Thread(target=runwebserver)

        thread1.start()
        thread2.start()
        thread1.join()
        thread2.join()

    if command == 'runbotserver':
        thread1 = threading.Thread(target=runbotserver)

        thread1.start()
        thread1.join()

    if command == 'runwebserver':
        thread1 = threading.Thread(target=runwebserver)

        thread1.start()
        thread1.join()

    elif command == 'makemigrations':
        log_print(f"Running command: {command}")
        makemigrations()

    elif command == 'migrate':
        log_print(f"Running command: {command}")
        migrate()

    elif command == 'clearlogs':
        LOG_FILE.unlink(missing_ok=True)
        log_print('Logs cleared')

    elif command == 'help':
        log_print(mess_help)
    else:
        log_print(mess_error)

if __name__ == '__main__':
    main()
