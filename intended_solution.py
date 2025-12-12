#!/usr/bin/env python3
import subprocess
import sys
import shlex
import re

ALLOWED_COMMANDS = {"ls", "grep", "cat"}

UNSAFE_PATTERN = re.compile(r"[;&|`$<>]")

def safe_arg(value: str):
    if UNSAFE_PATTERN.search(value):
        raise ValueError("Invalid: unsafe characters detected")
    return value

class CommandRunner:
    def run(self, user_input: str):
        user_input = user_input.strip()
        if not user_input:
            return "No command entered."

        parts = user_input.split()
        cmd = parts[0]

        try:
            if cmd == "help":
                return self.help_text()

            elif cmd == "list-files":
                path = safe_arg(parts[1]) if len(parts) > 1 else "."
                return self.run_ls(path)

            elif cmd == "search":
                if len(parts) < 3:
                    return "Usage: search <pattern> <path>"
                pattern = safe_arg(parts[1])
                path = safe_arg(parts[2])
                return self.run_grep(pattern, path)

            elif cmd == "view-file":
                if len(parts) < 2:
                    return "Usage: view-file <filename>"
                filename = safe_arg(parts[1])
                return self.run_cat(filename)

            else:
                return f"Unknown command: {cmd}"

        except ValueError as e:
            return str(e) + "\n"

    def _run_cmd(self, cmd, args):
        if cmd not in ALLOWED_COMMANDS:
            return "Invalid: command not allowed\n"

        full = [cmd] + args
        try:
            out = subprocess.run(full, capture_output=True, text=True)
            return out.stdout + out.stderr
        except Exception as e:
            return f"Error: {e}\n"

    def run_ls(self, path):
        return self._run_cmd("ls", [path])

    def run_grep(self, pattern, path):
        return self._run_cmd("grep", ["-R", pattern, path])

    def run_cat(self, filename):
        return self._run_cmd("cat", [filename])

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
        print(runner.run(line), end="")

if __name__ == "__main__":
    main()
