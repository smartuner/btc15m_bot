import time
import requests

def main():
    while True:
        try:
            response = requests.get("https://api.github.com")
            print("API Status:", response.status_code)
        except Exception as e:
            print("Fehler bei der API-Anfrage:", e)
        time.sleep(60)  # Warte 60 Sekunden

if __name__ == "__main__":
    main()
