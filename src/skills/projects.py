import os

def create_project(command: str):

    command = command.replace("create project", "").strip()

    if not command:
        print("No project name found")
        return

    project_name = command.replace(" ", "_").lower()

    base_path = os.path.join(os.getcwd(), project_name)
    os.makedirs(base_path, exist_ok=True)

    with open(os.path.join(base_path, "main.py"), "w") as f:
        f.write(f"print('Hello from {project_name}')")

    with open(os.path.join(base_path, "README.md"), "w") as f:
        f.write(f"# {project_name}")

    print(f"Project created: {project_name}")