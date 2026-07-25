import requests

def get_subdomains(domain):
    subs = _from_crtsh(domain)
    if subs:
        return subs

    print("crt.sh failed, trying hackertarget...")
    return _from_hackertarget(domain)


def _from_crtsh(domain):
    url = f"https://crt.sh/?q=%25.{domain}&output=json"
    headers = {"User-Agent": "Mozilla/5.0"}

    try:
        response = requests.get(url, headers=headers, timeout=20)
    except requests.exceptions.RequestException:
        return set()

    if response.status_code != 200 or not response.text.strip():
        return set()

    try:
        data = response.json()
    except requests.exceptions.JSONDecodeError:
        return set()

    subdomains = set()
    for entry in data:
        name = entry["name_value"]
        for line in name.split("\n"):
            subdomains.add(line.strip())

    return subdomains


def _from_hackertarget(domain):
    url = f"https://api.hackertarget.com/hostsearch/?q={domain}"

    try:
        response = requests.get(url, timeout=10)
    except requests.exceptions.RequestException:
        return set()

    if "error" in response.text.lower() or not response.text.strip():
        return set()

    subdomains = set()
    for line in response.text.splitlines():
        parts = line.split(",")
        if parts:
            subdomains.add(parts[0].strip())

    return subdomains