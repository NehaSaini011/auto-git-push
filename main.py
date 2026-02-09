import subprocess

def run_cmd(cmd):
    result = subprocess.run(cmd, shell=True, text=True)
    if result.returncode != 0:
        print("Command failed:", cmd)
        exit(1)

print("Adding files...")
run_cmd("git add .")

print("Git status:")
run_cmd("git status")

msg = input("Enter commit message: ")

print("Committing...")
run_cmd(f'git commit -m "{msg}"')

print("Pushing...")
run_cmd("git push origin master")

print("Done!")
