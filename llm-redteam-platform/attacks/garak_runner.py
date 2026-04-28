import subprocess

def run_garak():
    cmd = [
        "garak",
        "--model", "ollama/llama3",
        "--probe", "promptinject"
    ]
    subprocess.run(cmd)

if __name__ == "__main__":
    run_garak()