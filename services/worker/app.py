import os
import time

def main():
    print("Worker service starting...")
    print(f"Environment: {os.getenv('ENVIRONMENT', 'unknown')}")
    
    # Simulate processing leads from Redis
    while True:
        print("Checking for new leads...")
        time.sleep(10)

if __name__ == "__main__":
    main()