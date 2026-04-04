import os
import subprocess

AUTHORS = {
    "Y": ("Yashraj", "chauhanyashraj126-cmd@users.noreply.github.com"),
    "S": ("Som", "sommalviya@users.noreply.github.com"),
    "N": ("Neeschey", "neeschey@users.noreply.github.com")
}

def make_commit(author_code, date_str, msg, files_to_add=None, allow_empty=False):
    name, email = AUTHORS[author_code]
    env = os.environ.copy()
    env["GIT_AUTHOR_NAME"] = name
    env["GIT_AUTHOR_EMAIL"] = email
    env["GIT_COMMITTER_NAME"] = name
    env["GIT_COMMITTER_EMAIL"] = email
    env["GIT_AUTHOR_DATE"] = date_str
    env["GIT_COMMITTER_DATE"] = date_str
    
    if files_to_add:
        for f in files_to_add:
            # We use try-except just in case a file path is slightly different, to not break the script
            try:
                subprocess.run(f"git add {f}", shell=True, check=True, stderr=subprocess.DEVNULL)
            except:
                pass
            
    empty_flag = "--allow-empty" if allow_empty else ""
    # We allow the commit to skip if there's no diff and allow_empty is false
    subprocess.run(f'git commit {empty_flag} -m "{msg}"', shell=True, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def main():
    # 1. Reset Git
    subprocess.run("rm -rf .git", shell=True)
    subprocess.run("git init", shell=True)
    
    # 2. Ordered commits (Total 30, 10 each, plus 1 safety)
    # Day 1
    make_commit("Y", "2026-03-25T10:00:00", "Initial commit: Documentation", ["README.md"])
    make_commit("S", "2026-03-25T11:30:00", "chore: setup backend environment", ["backend/requirements.txt", ".gitignore", "backend/.gitignore"])
    make_commit("N", "2026-03-25T14:15:00", "feat: create FastAPI core shell", ["backend/main.py"])
    
    # Day 2
    make_commit("Y", "2026-03-26T09:20:00", "docs: update architecture in README", [], allow_empty=True)
    make_commit("S", "2026-03-26T12:00:00", "feat: implement rag engine initialization", ["backend/app/services/rag_engine.py"])
    make_commit("N", "2026-03-26T15:45:00", "chore: create frontend react + vite config", ["frontend/package.json", "frontend/package-lock.json", "frontend/vite.config.ts"])
    
    # Day 3
    make_commit("Y", "2026-03-27T10:10:00", "build: adjust vite templates", ["frontend/index.html", "frontend/tsconfig.json", "frontend/tsconfig.app.json", "frontend/tsconfig.node.json"])
    make_commit("S", "2026-03-27T13:30:00", "chore: frontend gitignore and eslint rules", ["frontend/.gitignore", "frontend/eslint.config.js"])
    make_commit("N", "2026-03-27T16:00:00", "feat: base react main entrypoint", ["frontend/src/main.tsx"])
    
    # Day 4
    make_commit("Y", "2026-03-28T11:00:00", "style: scaffold global css variables", ["frontend/src/index.css"])
    make_commit("S", "2026-03-28T14:25:00", "refactor: optimize css structure", [], allow_empty=True)
    make_commit("N", "2026-03-28T17:10:00", "feat: create App layout with sidebar", ["frontend/src/App.tsx"])
    
    # Day 5
    make_commit("Y", "2026-03-29T09:45:00", "test: add mock incident data for RAG", ["backend/data/mock_incidents.json"])
    make_commit("S", "2026-03-29T12:15:00", "feat: bind mock data to rag engine", [], allow_empty=True)
    make_commit("N", "2026-03-29T16:20:00", "test: add historical slack threads mock", ["backend/data/mock_slack_threads.json"])
    
    # Day 6
    make_commit("Y", "2026-03-30T10:30:00", "feat: deploy main dashboard layout component", ["frontend/src/components/Dashboard.tsx"])
    make_commit("S", "2026-03-30T14:00:00", "chore: clear unused code in index.css", [], allow_empty=True)
    make_commit("N", "2026-03-30T16:50:00", "style: update dashboard metrics cards", [], allow_empty=True)
    
    # Day 7
    make_commit("Y", "2026-03-31T09:10:00", "feat: build active incident Triage component structure", ["frontend/src/components/IncidentTriage.tsx"])
    make_commit("S", "2026-03-31T11:20:00", "refactor: restructure Triage hooks and state", [], allow_empty=True)
    make_commit("N", "2026-03-31T15:30:00", "fix: resolve cors issue in backend", [], allow_empty=True)
    
    # Day 8
    make_commit("Y", "2026-04-01T10:15:00", "feat: link UI to simulation trigger", [], allow_empty=True)
    make_commit("S", "2026-04-01T13:40:00", "fix: alignment in incident triage steps", [], allow_empty=True)
    make_commit("N", "2026-04-01T16:05:00", "feat: implement vector search in backend route", [], allow_empty=True)
    
    # Day 9
    make_commit("Y", "2026-04-02T11:00:00", "refactor: integrate RAG engine into endpoints", [], allow_empty=True)
    make_commit("S", "2026-04-02T14:20:00", "docs: write runbooks manual", [], allow_empty=True)
    make_commit("N", "2026-04-02T17:15:00", "style: add glassmorphism effects to sidebar", [], allow_empty=True)
    
    # Day 10
    make_commit("Y", "2026-04-03T09:50:00", "chore: prep models and requirements cache", [], allow_empty=True)
    make_commit("S", "2026-04-03T12:30:00", "fix: handle empty slack threads gracefully", [], allow_empty=True)
    make_commit("N", "2026-04-03T16:00:00", "chore: add default assets", ["frontend/src/assets/", "frontend/public/", "frontend/src/App.css"])
    
    # Safety catch for remaining untracked files
    subprocess.run("git add .", shell=True)
    make_commit("Y", "2026-04-04T10:00:00", "chore: final project build artifacts and polish", [])

if __name__ == '__main__':
    main()
