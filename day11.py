import time
import requests

def test_login_and_rate_limit(url: str, username: str, passwords: list[str]) -> None:
    print(f"[*] Testing login endpoint: {url}\n")

    with requests.Session() as session:
        session.headers.update({"User-Agent": "Python-Recon-Lab/1.0"})

        for attempt, password in enumerate(passwords, start=1):
            payload = {"username": username, "password": password}
            try:
                response = session.post(url, data=payload, timeout=5)

                if response.status_code == 429:
                    retry_after = response.headers.get("Retry-After", "unknown")
                    print(f"[!] Attempt {attempt}: RATE LIMITED (HTTP 429) | Retry-After: {retry_after}")
                    break

                print(f"[+] Attempt {attempt} ({password}): Status {response.status_code} | Size: {len(response.content)} bytes")
                time.sleep(0.3)  # Brief pause to avoid flooding
            except requests.RequestException as e:
                print(f"[!] Request failed on attempt {attempt}: {e}")
                break

if __name__ == "__main__":
    # Safe echo endpoint for testing requests.Session + POST mechanics
    target_url = "https://httpbin.org/post"
    test_passwords = ["123456", "password", "admin123", "qwerty", "letmein"]
    test_login_and_rate_limit(target_url, "lyn_test", test_passwords)