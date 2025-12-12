#!/usr/bin/env python3
import subprocess
import sys
import shlex

class CommandRunner:
    """
    A deliberately insecure command runner that you must secure.
    """

    def run(self, user_input: str):
        user_input = user_input.strip()
        if not user_input:
            return "No command entered."

        parts = user_input.split()
        cmd = parts[0]

        if cmd == "help":
            return self.help_text()

        elif cmd == "list-files":
            return self.list_files(parts[1] if len(parts) > 1 else ".")

        elif cmd == "search":
            if len(parts) < 3:
                return "Usage: search <pattern> <path>"
            return self.search(parts[1], parts[2])

        elif cmd == "view-file":
            if len(parts) < 2:
                return "Usage: view-file <filename>"
            return self.view_file(parts[1])

        else:
            return f"Unknown command: {cmd}"

    def list_files(self, path):
        command = f"ls {path}"
        try:
            out = subprocess.run(command, shell=True, capture_output=True, text=True)
            return out.stdout + out.stderr
        except Exception as e:
            return f"Error: {e}"

    def search(self, pattern, path):
        command = f"grep -R {pattern} {path}"
        try:
            out = subprocess.run(command, shell=True, capture_output=True, text=True)
            return out.stdout + out.stderr
        except Exception as e:
            return f"Error: {e}"

    def view_file(self, filename):
        command = f"cat {filename}"
        try:
            out = subprocess.run(command, shell=True, capture_output=True, text=True)
            return out.stdout + out.stderr
        except Exception as e:
            return f"Error: {e}"

    def help_text(self):
        return (
            "Available commands:\n"
            "  list-files [path]\n"
            "  search <pattern> <path>\n"
            "  view-file <filename>\n"
            "  help\n"
        )

def main():
    runner = CommandRunner()
    print("CommandRunner ready. Enter commands:")
    for line in sys.stdin:
        output = runner.run(line)
        print(output, end="")

if __name__ == "__main__":
    main()
