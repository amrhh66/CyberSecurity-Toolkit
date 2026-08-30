import threading
import queue
import dns.resolver
import dns.reversename
x = input("If you wanna resolve a domain name to an IP address, press 1 then enter, if you wanna resolve an IP address to a domain name, press 2 then enter , If u wanna analyse the resource records of a domain type 3, If u wanna do subdomain mapping type 4 : ")
THREAD_COUNT = 100 
word_inbox = queue.Queue()
print_lock = threading.Lock()
subdomains = [
    "www", "mail", "ftp", "localhost", "webmail", "smtp", "pop", "imap", 
    "ns1", "ns2", "dns", "test", "staging", "dev", "admin", "administrator", 
    "portal", "vpn", "remote", "firewall", "router", "gateway", "cpanel", 
    "whm", "blog", "shop", "store", "api", "app", "auth", "login", 
    "dashboard", "status", "support", "help", "kb", "docs", "wiki", 
    "git", "github", "gitlab", "jenkins", "ci", "cd", "metrics", 
    "grafana", "prometheus", "kibana", "elasticsearch", "redis", "db", 
    "database", "sql", "mysql", "postgres", "oracle", "mongo", "internal", 
    "intranet", "extranet", "corp", "corporate", "hr", "payroll", "finance", 
    "accounting", "marketing", "sales", "crm", "erp", "sap", "sharepoint", 
    "cloud", "aws", "azure", "gcp", "s3", "storage", "cdn", "assets", 
    "static", "media", "images", "img", "css", "js", "download", "downloads", 
    "files", "backup", "bak", "old", "new", "temp", "demo", "sandbox", 
    "mobile", "m", "ios", "android", "graphql", "rest", "ws", "websocket", 
    "chat", "matrix", "slack", "jira", "confluence", "trello", "asana", 
    "secure", "payment", "pay", "checkout", "billing"
]
def dns_resolve_domain(domain):
    try:
        answers = dns.resolver.resolve(domain, 'A' )
        for rdata in answers:
            print(f"[*] {domain} resolves to {rdata.address}")
            break
    except Exception as e:
        print(f"[!] Error resolving domain {domain}: {e}")

def dns_resolve_ip(ip):
    try:
        name = dns.reversename.from_address(ip)
        answers = dns.resolver.resolve(name, 'PTR')
        for rdata in answers:
            print(f"[*] {ip} resolves to {rdata.to_text()}")
    except Exception as e:
        print(f"[!] Error resolving IP {ip}: {e}")
def resource_record_analysis(domain):
    record_types = ['A', 'AAAA', 'MX', 'NS', 'TXT', 'SOA']
    print(f"\n[+] Analyzing Resource Records for {domain}...")
    for r_type in record_types:
        try:
            answers = dns.resolver.resolve(domain, r_type)
            print(f"\n--- {r_type} Records ---")
            for rdata in answers:
                print(f"  [*] {rdata.to_text()}")
        except (dns.resolver.NoAnswer, dns.resolver.NXDOMAIN):
            print(f"\n--- {r_type} Records ---")
            print(f"  [-] None found.")
        except Exception as e:
            print(f"\n--- {r_type} Records ---")
            print(f"  [!] Error: {e}")
def check_subdomain(target_domain):
    
    while True:
        sub = word_inbox.get()
        full_url = f"{sub}.{target_domain}"
        
        try:
            answers = dns.resolver.resolve(full_url, 'A')
            with print_lock:
                for rdata in answers:
                    print(f"[+] Found: {full_url} -> {rdata.address}")
        except (dns.resolver.NXDOMAIN, dns.resolver.NoAnswer):
            pass 
        except Exception:
            pass 
        word_inbox.task_done()

def run_subdomain_mapper(target_domain):
    
    print(f"\n[+] Starting Subdomain Mapping for {target_domain}...")

    
    for _ in range(THREAD_COUNT):
        t = threading.Thread(target=check_subdomain, args=(target_domain,))
        t.daemon = True
        t.start()

    
    for sub in subdomains:
        word_inbox.put(sub)

    
    word_inbox.join()
    print("[+] Subdomain mapping complete!") 
if x =='1':
    domain = input("Enter the domain name to resolve: ")
    dns_resolve_domain(domain)
elif x =='2':
    ip = input("Enter the IP address to resolve: ")
    dns_resolve_ip(ip)
elif x=='3' :
    domain = input("Enter the domain name to resolve: ")
    resource_record_analysis(domain)
elif x=='4' :
    target_domain = input("Enter the target domain for subdomain mapping: ")
    run_subdomain_mapper(target_domain)