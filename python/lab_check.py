import platform
import socket
import sys


def main():
    print("Security Lab Development Environment")
    print("------------------------------------")
    print(f"Hostname: {socket.gethostname()}")
    print(f"Operating System: {platform.system()} {platform.release()}")
    print(f"Python: {sys.version.split()[0]}")


if __name__ == "__main__":
    main()
