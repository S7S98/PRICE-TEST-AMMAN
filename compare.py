import subprocess

tests = {
    "Petra": "petra.yaml",
}

for app, file in tests.items():
    print(f"\n===== {app} =====")

    result = subprocess.run(
        ["C:/Program Files/Git/bin/bash.exe", "-lc", f'maestro test "{file}" --platform android'],
        capture_output=True,
        text=True,
        cwd=r"C:\Users\Rama Zahran\Desktop"
    )

    print(result.stdout)
    if result.stderr:
        print("ERROR:", result.stderr)
