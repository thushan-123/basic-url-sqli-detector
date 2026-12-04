
import requests

url = "http://127.0.0.1/SQL/sqli-labs-master/Less-1/index.php"

# SQL injection payload
payload = "'"

# Send GET request
params = {
    "id": payload
}

def check_sql_names():
    print("Testing:", url)

    try:
        response = requests.get(url, params=params, timeout=10)

        response_text = response.text.lower()

        if "mysql" in response_text:
            print("[+] Possible MySQL error detected")

        elif "native client" in response_text:
            print("[+] Possible MSSQL error detected")

        elif "syntax error" in response_text:
            print("[+] Possible SQL syntax error detected")

        elif "ora-" in response_text:
            print("[+] Possible Oracle error detected")

        else:
            print("[-] No recognizable database error detected")

    except requests.exceptions.RequestException as error:
        print("Request failed:", error)

