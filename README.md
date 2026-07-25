# domrecon

A lightweight subdomain and port recon tool. Given a domain, it finds subdomains, scans them for open ports, and grabs HTTP headers from live web services.

## Features

- Subdomain discovery via crt.sh (with hackertarget.com fallback)
- Port scanning for common ports (21, 22, 80, 443, 8080, 8443)
- HTTP header grabbing (status, server, final URL after redirects)
- Multithreaded scanning for speed
- JSON export

## Installation

```bash
git clone https://github.com/<your-username>/domrecon.git
cd domrecon
pip install -r requirements.txt
```

## Usage

```bash
python3 main.py <domain>
```

Options:

| Flag | Description | Default |
|------|-------------|---------|
| `-o`, `--output` | Output JSON file path | `<domain>_report.json` |
| `-w`, `--workers` | Number of parallel workers | `20` |

### Example

```bash
python3 main.py scanme.nmap.org -o result.json -w 30
```

Output:

scanme.nmap.org (45.33.32.156) -> open ports: [22, 80]
[80] status=200 server=Apache/2.4.7 (Ubuntu) final_url=http://scanme.nmap.org/

Saved 1 results to result.json


## Project structure

domrecon/
├── main.py
├── recon/
│ ├── init.py
│ ├── subdomains.py
│ ├── scanner.py
│ └── http_info.py
├── requirements.txt
└── README.md


## Disclaimer

Only use this tool against domains you own or have explicit permission to test.