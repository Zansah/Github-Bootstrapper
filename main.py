import argparse
import sys
from dotenv import load_dotenv
from bootstrapper.auth import get_github_client

def main():
    load_dotenv()
    parser = argparse.ArgumentParser(description="GitHub Workspace Bootstrapper")
    parser.add_argument("--version", action="version", version="0.1.0")
    args = parser.parse_args()
    
    print("GitHub Bootstrapper initialized.")
    try:
        client = get_github_client()
        user = client.get_user()
        print(f"Successfully authenticated as: {user.login}")
        print(f"API rate limit remaining: {client.rate_limiting[0]} / {client.rate_limiting[1]}")
        print("Authentication works.")
    except ValueError as e:
        print(f"Authentication failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted by user.")
        sys.exit(1)