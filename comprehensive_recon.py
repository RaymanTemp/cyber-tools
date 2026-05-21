#!/usr/bin/env python3
import requests
import dns.resolver
import socket
import time
import concurrent.futures
from urllib.parse import urljoin
import warnings
warnings.filterwarnings('ignore')

class EuskadiRecon:
    def __init__(self, domain="okx.com"):
        self.domain = domain
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36'
        })
        self.found_subdomains = []
        self.found_endpoints = []
        
    def check_subdomain(self, subdomain):
        """Check if subdomain is accessible"""
        full_domain = f"{subdomain}.{self.domain}"
        try:
            # Check HTTPS first
            response = self.session.get(f"https://{full_domain}", 
                                      timeout=5, 
                                      allow_redirects=False, 
                                      verify=False)
            if response.status_code in [200, 301, 302, 403, 401, 500]:
                return full_domain, response.status_code, "HTTPS"
        except:
            pass
            
        try:
            # Check HTTP
            response = self.session.get(f"http://{full_domain}", 
                                      timeout=5, 
                                      allow_redirects=False)
            if response.status_code in [200, 301, 302, 403, 401, 500]:
                return full_domain, response.status_code, "HTTP"
        except:
            pass
            
        return None
    
    def subdomain_enumeration(self):
        """Comprehensive subdomain enumeration"""
        subdomains = [
            # Common subdomains
            'www', 'api', 'app', 'admin', 'test', 'dev', 'staging', 
            'beta', 'demo', 'secure', 'login', 'auth', 'portal',
            
            # Technical subdomains
            'mail', 'webmail', 'smtp', 'pop', 'imap', 'mx', 'ns1', 'ns2',
            'dns', 'ftp', 'sftp', 'ssh', 'vpn', 'remote', 'proxy',
            
            # Content & Media
            'cdn', 'static', 'assets', 'media', 'images', 'files', 'upload',
            'download', 'docs', 'help', 'support', 'blog', 'news',
            
            # Services
            'shop', 'store', 'payment', 'checkout', 'cart', 'search',
            'analytics', 'stats', 'monitor', 'status', 'health',
            
            # Development & Staging
            'jenkins', 'ci', 'build', 'deploy', 'git', 'svn', 'repo',
            'docker', 'k8s', 'kubernetes', 'rancher', 'grafana',
            
            # Admin panels
            'cpanel', 'whm', 'plesk', 'phpmyadmin', 'mysql', 'db',
            'database', 'redis', 'elastic', 'kibana', 'prometheus',
            
            # Cloud & Infrastructure
            'aws', 'azure', 'gcp', 'cloud', 'backup', 'archive',
            'lb', 'loadbalancer', 'gateway', 'firewall', 'waf',
            
            # Business specific
            'customer', 'client', 'partner', 'vendor', 'supplier',
            'crm', 'erp', 'hr', 'finance', 'accounting'
        ]
        
        print(f"[*] Enumerating {len(subdomains)} subdomains for {self.domain}")
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
            future_to_subdomain = {executor.submit(self.check_subdomain, sub): sub 
                                 for sub in subdomains}
            
            for future in concurrent.futures.as_completed(future_to_subdomain):
                result = future.result()
                if result:
                    domain, status, protocol = result
                    self.found_subdomains.append((domain, status, protocol))
                    print(f"[+] Found: {domain} (Status: {status}, Protocol: {protocol})")
                    
        return self.found_subdomains
    
    def technology_detection(self, url):
        """Detect technologies used by the application"""
        try:
            response = self.session.get(url, timeout=10, verify=False)
            headers = response.headers
            content = response.text[:10000]  # First 10KB
            
            technologies = []
            
            # Server detection
            if 'server' in headers:
                technologies.append(f"Server: {headers['server']}")
            
            # Framework detection
            if 'x-powered-by' in headers:
                technologies.append(f"Powered by: {headers['x-powered-by']}")
                
            # CDN detection
            if 'cloudflare' in str(headers).lower():
                technologies.append("CDN: Cloudflare")
            if 'cf-ray' in headers:
                technologies.append(f"Cloudflare Ray: {headers['cf-ray']}")
                
            # Application insights
            if 'okx' in content.lower() or 'okx' in str(headers).lower():
                technologies.append("Application: OKX Exchange")
                
            # Security headers
            security_headers = ['x-frame-options', 'x-xss-protection', 
                              'x-content-type-options', 'strict-transport-security',
                              'content-security-policy']
            for header in security_headers:
                if header in headers:
                    technologies.append(f"Security: {header}")
                    
            return technologies
            
        except Exception as e:
            return [f"Error: {str(e)}"]
    
    def directory_bruteforce(self, base_url):
        """Brute force common directories"""
        directories = [
            # Admin/Management
            'admin', 'administrator', 'management', 'manager', 'control',
            'panel', 'dashboard', 'console', 'cp', 'controlpanel',
            
            # API endpoints
            'api', 'v1', 'v2', 'v3', 'rest', 'graphql', 'webhook',
            'endpoints', 'services', 'microservices',
            
            # Authentication
            'login', 'signin', 'auth', 'authentication', 'oauth', 'sso',
            'register', 'signup', 'forgot', 'reset', 'password',
            
            # Development
            'dev', 'development', 'test', 'testing', 'debug', 'staging',
            'beta', 'alpha', 'demo', 'sandbox', 'playground',
            
            # Documentation
            'docs', 'documentation', 'help', 'support', 'faq', 'manual',
            'guide', 'tutorial', 'wiki', 'readme',
            
            # File operations
            'upload', 'uploads', 'download', 'downloads', 'files', 'file',
            'media', 'images', 'img', 'static', 'assets', 'resources',
            
            # Database/Config
            'config', 'configuration', 'settings', 'env', 'database',
            'db', 'backup', 'backups', 'dump', 'sql', 'phpmyadmin',
            
            # Common web files
            'robots.txt', 'sitemap.xml', '.well-known', 'favicon.ico',
            'crossdomain.xml', 'humans.txt', 'security.txt',
            
            # Hidden/Sensitive
            '.git', '.svn', '.env', '.htaccess', '.htpasswd', 'wp-admin',
            'wp-content', 'wp-includes', 'web.config', 'composer.json'
        ]
        
        print(f"[*] Directory bruteforcing {base_url}")
        found_dirs = []
        
        for directory in directories:
            try:
                url = urljoin(base_url, directory)
                response = self.session.get(url, timeout=5, allow_redirects=False, verify=False)
                
                if response.status_code in [200, 301, 302, 401, 403]:
                    found_dirs.append((url, response.status_code))
                    print(f"[+] Directory found: {url} (Status: {response.status_code})")
                    
            except:
                pass
            
            time.sleep(0.1)  # Rate limiting
            
        return found_dirs

# Initialize reconnaissance
recon = EuskadiRecon()

# Run subdomain enumeration
print("=" * 60)
print("SUBDOMAIN ENUMERATION")
print("=" * 60)
subdomains = recon.subdomain_enumeration()

# Technology detection on main domain
print("\n" + "=" * 60)
print("TECHNOLOGY DETECTION")
print("=" * 60)
tech = recon.technology_detection("https://www.okx.com/")
for t in tech:
    print(f"[+] {t}")

# Directory bruteforce on main domain
print("\n" + "=" * 60)
print("DIRECTORY ENUMERATION")
print("=" * 60)
dirs = recon.directory_bruteforce("https://www.okx.com/")

print(f"\n[*] Summary:")
print(f"[*] Subdomains found: {len(subdomains)}")
print(f"[*] Directories found: {len(dirs)}")
