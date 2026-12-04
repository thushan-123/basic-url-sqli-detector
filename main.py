import detector

print("Footprint URL-Base SQL  Injection Detector \n")

url = None

print ("Enter URL")
url = input()

if url is None:
    url = "http://127.0.0.1/SQL/sqli-labs-master/Less-1/index.php"

detector.check_sql_names(url)
