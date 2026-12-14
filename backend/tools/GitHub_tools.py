def clone_repository(repo_url, dest_path):
    try:
        Repo.clone_from(repo_url, dest_path)
        print(f"Repository {repo_url} has been cloned to {dest_path}")
    except GitCommandError as e:
        print(f"An error occurred while cloning repository: {e}")

def push_to_repository(repo, branch, commit_message, content):
    try:
        repo.git.add(A=True)
        repo.git.commit(m=commit_message)
        repo.git.push("origin", branch)
        print(f"Changes pushed to {repo_url}")
    except GitCommandError as e:
        print(f"An error occurred while pushing to repository: {e}")

def pull_from_repository(repo, branch):
    try:
        repo.git.pull("origin", branch)
        print(f"Changes pulled from {repo_url}")
    except GitCommandError as e:
        print(f"An error occurred while pulling from repository: {e}")

def create_branch(repo, branch_name, commit_sha):
    try:
        repo.git.checkout('-b', branch_name)
        print(f"Branch {branch_name} created")
    except GitCommandError as e:
        print(f"An error occurred while creating branch: {e}")

def manage_branch(repo, branch_name, action, commit_sha):
    try:
        if action == 'switch':
            repo.git.checkout(branch_name)
            print(f"Switched to branch {branch_name}")
        elif action == 'delete':
            repo.git.branch('-D', branch_name)
            print(f"Branch {branch_name} deleted")
    except GitCommandError as e:
        print(f"An error occurred while managing branch: {e}")