import os
import time

def main():
    print("CRM Sync service starting...")
    print(f"Environment: {os.getenv('ENVIRONMENT', 'unknown')}")
    
    # Simulate syncing to external CRM
    while True:
        print("Syncing leads to CRM...")
        time.sleep(15)

if __name__ == "__main__":
    main()