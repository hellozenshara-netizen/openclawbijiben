import os
import subprocess

# Configuration
pat_token = os.environ.get('GITHUB_PAT')
repo_url = "https://github.com/hellozenshara-netizen/openclawbijiben.git"
auth_repo_url = f"https://{pat_token}@github.com/hellozenshara-netizen/openclawbijiben.git"
workspace_dir = r"C:\Users\Kevin\.openclaw\workspace"

def run_git(args):
    result = subprocess.run(["git"] + args, cwd=workspace_dir, capture_output=True, text=True)
    return result

# 1. Initialize git if not exists
if not os.path.exists(os.path.join(workspace_dir, ".git")):
    print("Initializing Git...")
    run_git(["init"])

# 2. Configure user if not set
run_git(["config", "user.name", "OpenClaw Agent"])
run_git(["config", "user.email", "agent@openclaw.ai"])

# 3. Add remote
run_git(["remote", "remove", "origin"])
res = run_git(["remote", "add", "origin", auth_repo_url])

# 4. Create .gitignore if none to exclude sensitive files
if not os.path.exists(os.path.join(workspace_dir, ".gitignore")):
    with open(os.path.join(workspace_dir, ".gitignore"), "w") as f:
        f.write(".env\n*.log\nconfig.json\nsecrets.json\n")

# 5. Commit and Push
print("Adding files...")
run_git(["add", "MEMORY.md", "memory/", "AGENTS.md", "USER.md", "subagents/", "SOUL.md"])
print("Committing...")
run_git(["commit", "-m", "chore: daily memory sync 2026-02-26 [Falcon-Swarm & Tech-Lab Established]"])

print("Pushing to GitHub...")
push_res = run_git(["push", "-u", "origin", "main", "--force"])
if push_res.returncode == 0:
    print("Successfully pushed to GitHub!")
else:
    # Try pushing back to master if main doesn't work
    print(f"Error pushing to main: {push_res.stderr}")
    print("Trying push to master...")
    run_git(["push", "-u", "origin", "master", "--force"])
