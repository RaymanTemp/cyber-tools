#!/usr/bin/env python3
import requests
import json
from urllib.parse import urljoin
import warnings
warnings.filterwarnings('ignore')

def test_api_endpoints():
    """Test various API endpoints discovered from robots.txt"""
    base_url = "https://www.euskadi.eus"
    endpoints = [
        # From robots.txt
        "/api/",
        "/v1/",
        "/v2/",
        "/v3/",
        "/v4/", 
        "/v5/",
        "/priapi/",
        
        # Common API paths for crypto exchanges
        "/api/v1/",
        "/api/v2/",
        "/api/v3/",
        "/api/v4/",
        "/api/v5/",
        "/api/v1/ping",
        "/api/v1/time",
        "/api/v1/exchangeInfo",
        "/api/v1/ticker/24hr",
        "/api/v1/depth",
        "/api/v1/klines",
        "/api/v5/market/tickers",
        "/api/v5/market/ticker",
        "/api/v5/market/books",
        "/api/v5/market/candles",
        "/api/v5/public/instruments",
        "/api/v5/public/time",
        "/api/v5/public/currencies",
        
        # Account/Auth endpoints (should be protected)
        "/api/v5/account/balance",
        "/api/v5/account/positions",
        "/api/v5/account/bills",
        "/api/v5/account/config",
        "/api/v5/trade/order",
        "/api/v5/trade/orders-pending",
        "/api/v5/trade/orders-history",
        
        # Admin endpoints
        "/api/admin/",
        "/api/admin/users",
        "/api/admin/config",
        "/api/admin/status",
        
        # Internal endpoints
        "/internal/",
        "/internal/api/",
        "/internal/health",
        "/internal/metrics",
        "/internal/status",
        
        # Debug/Development
        "/debug/",
        "/dev/",
        "/test/",
        "/staging/",
        
        # Configuration files
        "/config",
        "/config.json",
        "/config.yml", 
        "/config.xml",
        "/app.config",
        "/settings.json",
        "/env.json",
        
        # Documentation
        "/swagger/",
        "/swagger-ui/",
        "/api-docs/",
        "/documentation/",
        "/docs/api/",
        "/openapi.json",
        "/swagger.json",
        
        # Health/Status checks
        "/health",
        "/status",
        "/ping",
        "/version",
        "/info",
        "/metrics",
        "/actuator/",
        "/actuator/health",
        "/actuator/info",
        "/actuator/metrics",
        "/actuator/env",
        "/actuator/configprops"
    ]
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    found_endpoints = []
    
    print("[*] Testing API endpoints...")
    
    for endpoint in endpoints:
        try:
            url = urljoin(base_url, endpoint)
            response = requests.get(url, headers=headers, timeout=10, verify=False, allow_redirects=False)
            
            if 200 <= response.status_code < 300:
                content_type = response.headers.get('content-type', '').lower()
                content_preview = response.text[:200] if len(response.text) > 0 else "Empty response"
                
                found_endpoints.append({
                    'url': url,
                    'status': response.status_code,
                    'content_type': content_type,
                    'preview': content_preview
                })
                
                print(f"[+] {url} - Status: {response.status_code} - Type: {content_type}")
                if 'json' in content_type:
                    try:
                        json_data = response.json()
                        print(f"    JSON preview: {str(json_data)[:150]}...")
                    except:
                        pass
                
            elif response.status_code in [401, 403]:
                print(f"[!] {url} - Status: {response.status_code} (Protected endpoint)")
                found_endpoints.append({
                    'url': url,
                    'status': response.status_code,
                    'protected': True
                })
                
        except Exception as e:
            pass
    
    return found_endpoints

# Test API endpoints
api_results = test_api_endpoints()
print(f"\n[*] Found {len(api_results)} responsive endpoints")
