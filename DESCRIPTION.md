# Secure the Command Runner!

## Summary
Your task is to secure a Python tool that is vulnerable to command injection.  
The existing code uses `subprocess.run(..., shell=True)` and directly inserts untrusted user input into commands.  
You must modify the code to safely run only allowed commands while preserving correct behavior.

When all tests pass, the checker will print the flag.

---

## Background

The application is a small “CommandRunner” utility used internally to:
- list files in a directory  
- search for patterns in files  
- view a file's contents  

However, the tool builds shell commands using string concatenation and executes them with `shell=True`.  
This allows a malicious user to inject arbitrary system commands.

You must secure the tool while preserving all legitimate functionality.

---

## Your Tasks

Modify `modify_me.py` to:

### 1. Remove all uses of `shell=True`
You must switch to list-form subprocess arguments.

### 2. Add an allow-list of safe commands
Permitted system commands:
- `ls`
- `grep`
- `cat`

The application must refuse to run anything else.

### 3. Sanitize all user input
The user's inputs must NOT be allowed to contain:
- `;`  
- `|`  
- `&&`  
- `||`  
- `$()`  
- backticks  
- `>` / `<` redirects  
- other shell metacharacters  

If unsafe, reject the operation with a clean error message.

### 4. Preserve all correct behavior
The tests expect the original features to still work.

---

## Files Provided

- `modify_me.py` — You must edit this file.
- `checker` — Tests your solution. Do not modify.
- `.init` — Applies file permissions. Do not modify.
- `backups/modify_me.py` — Unmodified original code.

---

## Goal

Avoid code execution vulnerabilities and ensure ONLY safe commands execute.  
When your implementation passes all tests, the flag will be printed.

Good luck!
