import requests
from bs4 import BeautifulSoup
from colorama import init, Fore, Back, Style
from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm
import html

init(autoreset=True)

VERSION = "1.0"

def banner():
    print(Fore.CYAN + Style.BRIGHT + f"""
    ========================================
    WebVulnScanner - Advanced Web Vulnerability Scanner 2025
    Version {VERSION}
    ========================================
    """)

def menu():
    print(Fore.GREEN + "Pilih jenis scan:")
    print("1. SQL Injection")
    print("2. XSS")
    print("3. CSRF")
    print("4. Open Redirects")
    print("5. Directory Traversal")
    print("6. SSRF")
    print("7. RCE")
    print("8. Full Scan (All)")
    print("9. Keluar")
    choice = input(Fore.YELLOW + "Masukkan pilihan (1-9): ")
    return choice

def scan_sql_injection(url):
    payloads = ["' OR '1'='1", "' OR 1=1 --", "admin' --", "' UNION SELECT 1,2,3 --", "'; DROP TABLE users; --", "' AND SLEEP(5) --"]
    vulnerable = False
    try:
        normal_response = requests.post(url + '/login', data={'username': 'test', 'password': 'test'}, timeout=5)
        normal_length = len(normal_response.text)
        normal_time = normal_response.elapsed.total_seconds()
    except:
        normal_length = 0
        normal_time = 0
    for payload in tqdm(payloads, desc="SQL Injection", unit="payload"):
        data = {'username': payload, 'password': 'password'}
        try:
            response = requests.post(url + '/login', data=data, timeout=10)
            if ("You have an error in your SQL syntax" in response.text or
                "mysql_fetch" in response.text or
                "ORA-" in response.text or
                abs(len(response.text) - normal_length) > 100 or
                response.elapsed.total_seconds() > normal_time + 4 or
                "Welcome" in response.text or "logged in" in response.text.lower()):
                vulnerable = True
                break
        except:
            pass
    return {"SQL Injection": vulnerable}

def scan_xss(url):
    payloads = ["<script>alert('XSS')</script>", "<img src=x onerror=alert('XSS')>", "<svg onload=alert('XSS')>"]
    vulnerable = False
    for payload in tqdm(payloads, desc="XSS", unit="payload"):
        data = {'comment': payload}
        try:
            response = requests.post(url + '/comment', data=data, timeout=5)
            if payload in response.text and not html.escape(payload) in response.text:
                vulnerable = True
                break
        except:
            pass
    return {"XSS": vulnerable}

def scan_csrf(url):
    try:
        response = requests.get(url, timeout=5)
        soup = BeautifulSoup(response.text, 'html.parser')
        forms = soup.find_all('form')
        token_names = ['csrf_token', 'csrf', 'token', '_token', 'authenticity_token']
        vulnerable = any(not any(form.find('input', {'name': name}) for name in token_names) for form in forms)
    except:
        vulnerable = False
    return {"CSRF": vulnerable}

def scan_open_redirects(url):
    payloads = ["//evil.com", "/\\evil.com", "http://evil.com"]
    vulnerable = False
    for payload in tqdm(payloads, desc="Open Redirects", unit="payload"):
        try:
            response = requests.get(url + '/redirect?url=' + payload, timeout=5, allow_redirects=False)
            if response.status_code in [301, 302] and 'evil.com' in response.headers.get('Location', ''):
                vulnerable = True
                break
        except:
            pass
    return {"Open Redirects": vulnerable}

def scan_directory_traversal(url):
    payloads = ["../../../etc/passwd", "..\\..\\..\\windows\\system32\\config\\sam", "../../../../../../etc/passwd"]
    vulnerable = False
    for payload in tqdm(payloads, desc="Directory Traversal", unit="payload"):
        try:
            response = requests.get(url + '/file?path=' + payload, timeout=5)
            if "root:" in response.text or "Administrator" in response.text:
                vulnerable = True
                break
        except:
            pass
    return {"Directory Traversal": vulnerable}

def scan_ssrf(url):
    payloads = ["http://localhost:80", "http://127.0.0.1:22", "file:///etc/passwd"]
    vulnerable = False
    for payload in tqdm(payloads, desc="SSRF", unit="payload"):
        try:
            response = requests.get(url + '/fetch?url=' + payload, timeout=5)
            if "localhost" in response.text or "127.0.0.1" in response.text or "root:" in response.text:
                vulnerable = True
                break
        except:
            pass
    return {"SSRF": vulnerable}

def scan_rce(url):
    payloads = ["; ls", "| cat /etc/passwd", "`whoami`"]
    vulnerable = False
    for payload in tqdm(payloads, desc="RCE", unit="payload"):
        data = {'cmd': payload}
        try:
            response = requests.post(url + '/exec', data=data, timeout=5)
            if "root" in response.text or "bin" in response.text or "uid" in response.text:
                vulnerable = True
                break
        except:
            pass
    return {"RCE": vulnerable}

def generate_report(results, url):
    report = f"""
    <html>
    <head><title>Scan Report for {url}</title></head>
    <body>
    <h1>Web Vulnerability Scan Report</h1>
    <p>URL: {html.escape(url)}</p>
    <ul>
    """
    for vuln, found in results.items():
        status = "Vulnerable" if found else "Not Vulnerable"
        color = "red" if found else "green"
        report += f"<li><span style='color:{color}'>{vuln}: {status}</span></li>"
    report += """
    </ul>
    <p>BY 400HI</p>
    </body>
    </html>
    """
    with open("scan_report.html", "w") as f:
        f.write(report)
    print(Fore.GREEN + "Report saved to scan_report.html")

def full_scan(url):
    scans = [scan_sql_injection, scan_xss, scan_csrf, scan_open_redirects, scan_directory_traversal, scan_ssrf, scan_rce]
    results = {}
    with ThreadPoolExecutor(max_workers=7) as executor:
        futures = {executor.submit(scan, url): scan.__name__ for scan in scans}
        for future in as_completed(futures):
            res = future.result()
            results.update(res)
    return results

def main():
    banner()
    url = input(Fore.YELLOW + "Masukkan URL website (contoh: http://example.com): ")
    while True:
        choice = menu()
        if choice == '1':
            result = scan_sql_injection(url)
            print(Fore.RED if result["SQL Injection"] else Fore.GREEN + f"SQL Injection: {'Vulnerable' if result['SQL Injection'] else 'Not Vulnerable'}")
        elif choice == '2':
            result = scan_xss(url)
            print(Fore.RED if result["XSS"] else Fore.GREEN + f"XSS: {'Vulnerable' if result['XSS'] else 'Not Vulnerable'}")
        elif choice == '3':
            result = scan_csrf(url)
            print(Fore.RED if result["CSRF"] else Fore.GREEN + f"CSRF: {'Vulnerable' if result['CSRF'] else 'Not Vulnerable'}")
        elif choice == '4':
            result = scan_open_redirects(url)
            print(Fore.RED if result["Open Redirects"] else Fore.GREEN + f"Open Redirects: {'Vulnerable' if result['Open Redirects'] else 'Not Vulnerable'}")
        elif choice == '5':
            result = scan_directory_traversal(url)
            print(Fore.RED if result["Directory Traversal"] else Fore.GREEN + f"Directory Traversal: {'Vulnerable' if result['Directory Traversal'] else 'Not Vulnerable'}")
        elif choice == '6':
            result = scan_ssrf(url)
            print(Fore.RED if result["SSRF"] else Fore.GREEN + f"SSRF: {'Vulnerable' if result['SSRF'] else 'Not Vulnerable'}")
        elif choice == '7':
            result = scan_rce(url)
            print(Fore.RED if result["RCE"] else Fore.GREEN + f"RCE: {'Vulnerable' if result['RCE'] else 'Not Vulnerable'}")
        elif choice == '8':
            results = full_scan(url)
            for vuln, found in results.items():
                print(Fore.RED if found else Fore.GREEN + f"{vuln}: {'Vulnerable' if found else 'Not Vulnerable'}")
            generate_report(results, url)
        elif choice == '9':
            break
        else:
            print(Fore.RED + "Pilihan tidak valid.")
    print(Fore.MAGENTA + "BY 400HI")

if __name__ == "__main__":
    main()
