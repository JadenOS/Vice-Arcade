import subprocess

command = [

        "java",
        "-Xms2G",
        "-Xmx4G",
        "-jar",
        "paper.jar",
        "--nogui",
        "PAUSE"
]

try:
        subprocess.run(command, check=False)
except KeyboardInterrupt:
        print("\n Server launch interrupted.")

input("\n Press enter to close.")