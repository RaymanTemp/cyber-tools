# 🛡️ CyberTools - Professional Security Toolkit

A comprehensive collection of security tools and utilities for reconnaissance, vulnerability scanning, exploitation, and bug bounty hunting.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Stars](https://img.shields.io/github/stars/rayman/cyber-tools?style=social)

## 📋 Table of Contents

- [Features](#features)
- [Quick Start](#quick-start)
- [Tools Overview](#tools-overview)
- [Installation](#installation)
- [Usage Examples](#usage-examples)
- [Contributing](#contributing)
- [License](#license)

## 🚀 Features

- **Reconnaissance**: Automated subdomain enumeration, API discovery, and target profiling
- **Vulnerability Scanning**: Deep vulnerability detection with custom patterns
- **Exploitation Framework**: Modular exploit analyzer for rapid testing
- **Bug Bounty Ready**: Optimized for web application security assessments
- **API Security**: Specialized tools for REST/GraphQL API analysis

## 🧰 Tools Overview

| Tool | Description | Status |
|------|-------------|--------|
| `comprehensive_recon.py` | Full-spectrum reconnaissance with subdomain enumeration | ✅ Production |
| `deep_vuln_scanner.py` | Advanced vulnerability scanner with pattern matching | ✅ Production |
| `exploit_analyzer.py` | Exploit analysis and validation framework | ✅ Production |
| `okx_vuln_hunter.py` | Specialized OKX protocol vulnerability hunter | ✅ Production |
| `api_discovery.py` | API endpoint discovery and documentation generator | ✅ Production |

## 📦 Installation

### Prerequisites

- Python 3.8+
- Required packages: `requests`, `urllib3`, `beautifulsoup4`, `aiohttp`

```bash
# Clone the repository
git clone https://github.com/rayman/cyber-tools.git
cd cyber-tools

# Install dependencies
pip install -r requirements.txt
```

## 💡 Usage Examples

### Comprehensive Reconnaissance

```python
from comprehensive_recon import ReconEngine

engine = ReconEngine(target="example.com")
results = engine.run()
print(f"Discovered {len(results)} subdomains")
```

### Deep Vulnerability Scanner

```python
from deep_vuln_scanner import VulnScanner

scanner = VulnScanner(
    target="https://target.com",
    threads=10,
    timeout=30
)
vulnerabilities = scanner.scan()
scanner.report("output.json")
```

## 📊 Activity

![GitHub last commit](https://img.shields.io/github/last-commit/rayman/cyber-tools)
![Open Issues](https://img.shields.io/github/issues/rayman/cyber-tools)
![Contributors](https://img.shields.io/github/contributors/rayman/cyber-tools)

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

**Author**: Rayman  
**Contact**: rayman@cyber.tools  
**Website**: https://github.com/rayman

*Built with ❤️ by security researchers, for security researchers*
