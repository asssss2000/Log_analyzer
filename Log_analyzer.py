# log_analyzer.py
import re
from collections import defaultdict

def analyze_log(file_path):
    failed_attempts = defaultdict(int)
    successful_logins = []
    suspicious_ips = []

    try:
        with open(file_path, 'r') as f:
            for line in f:
                # Detect failed login attempts
                fail_match = re.search(r"Failed password.*from (\d+\.\d+\.\d+\.\d+)", line)
                if fail_match:
                    ip = fail_match.group(1)
                    failed_attempts[ip] += 1

                # Detect successful logins
                success_match = re.search(r"Accepted password.*from (\d+\.\d+\.\d+\.\d+)", line)
                if success_match:
                    ip = success_match.group(1)
                    successful_logins.append(ip)

        # Flag suspicious IPs (more than 5 failed attempts)
        for ip, count in failed_attempts.items():
            if count > 5:
                suspicious_ips.append((ip, count))

        # Output results
        print(" Security Log Analysis Report\n")
        print(f" Successful Logins: {len(successful_logins)}")
        for ip in successful_logins:
            print(f"   - Successful login from {ip}")

        print(f"\n Suspicious IPs Detected: {len(suspicious_ips)}")
        if suspicious_ips:
            for ip, count in suspicious_ips:
                print(f"   - {ip}: {count} failed attempts (possible brute force attack)")
        else:
            print("   - No suspicious activity found.")

    except FileNotFoundError:
        print(" Error: Log file not found. Make sure 'auth.log' is in the current directory.")
    except Exception as e:
        print(f" An error occurred: {e}")

if __name__ == "__main__":
    analyze_log("auth.log")