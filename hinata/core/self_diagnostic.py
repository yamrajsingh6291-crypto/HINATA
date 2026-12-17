import ast
import json
import shutil
from pathlib import Path


class SelfDiagnostic:

    def __init__(self, project_root=None):
        self.root = (
            Path(project_root).resolve()
            if project_root
            else Path(__file__).resolve().parents[2]
        )

    def scan(self):
        results = []

        # Required project files
        required_files = [
            "main.py",
            "hinata/core/brain.py",
            "hinata/core/calculator.py",
            "hinata/core/emotion.py",
            "hinata/core/fact_memory.py",
            "hinata/core/language.py",
            "hinata/config/settings.py",
            "data/memory.json",
        ]

        for filename in required_files:
            path = self.root / filename
            status = "OK" if path.is_file() else "ERROR"
            results.append({
                "check": "File: " + filename,
                "status": status,
                "details": "Available" if status == "OK"
                           else "Required file missing"
            })

        # Model check
        model = self.root / "models/hinata.gguf"
        results.append({
            "check": "AI Model",
            "status": "OK" if model.is_file() else "ERROR",
            "details": "Model available" if model.is_file()
                       else "Model file missing"
        })

        # Python syntax check (does not execute project code)
        excluded = {
            "__pycache__",
            ".git",
            "venv",
            ".venv",
        }

        for path in self.root.rglob("*.py"):
            if any(part in excluded for part in path.parts):
                continue

            if "backup" in path.name.lower() or path.name.endswith(".bak"):
                continue

            try:
                source = path.read_text(encoding="utf-8")
                ast.parse(source, filename=str(path))
                results.append({
                    "check": "Syntax: " + str(path.relative_to(self.root)),
                    "status": "OK",
                    "details": "Python syntax valid"
                })
            except Exception as error:
                results.append({
                    "check": "Syntax: " + str(path.relative_to(self.root)),
                    "status": "ERROR",
                    "details": str(error)
                })

        # Memory JSON validation
        memory = self.root / "data/memory.json"

        try:
            data = json.loads(memory.read_text(encoding="utf-8"))

            valid = isinstance(data, list)

            results.append({
                "check": "Memory JSON",
                "status": "OK" if valid else "WARNING",
                "details": (
                    f"Valid JSON, {len(data)} entries"
                    if valid else "Expected a list of chat entries"
                )
            })
        except Exception as error:
            results.append({
                "check": "Memory JSON",
                "status": "ERROR",
                "details": str(error)
            })

        # llama-cli availability
        cli = shutil.which("llama-cli")

        results.append({
            "check": "llama-cli",
            "status": "OK" if cli else "WARNING",
            "details": cli or "llama-cli not found in PATH"
        })

        return results

    def report(self):
        results = self.scan()

        print("\n========== HINATA SYSTEM DIAGNOSTIC ==========\n")

        for item in results:
            print(f"[{item['status']}] {item['check']}")
            print(f"       {item['details']}\n")

        errors = sum(x["status"] == "ERROR" for x in results)
        warnings = sum(x["status"] == "WARNING" for x in results)
        passed = sum(x["status"] == "OK" for x in results)

        print("=============== SUMMARY ===============")
        print("Passed  :", passed)
        print("Warnings:", warnings)
        print("Errors  :", errors)
        print("=======================================")

        return results
