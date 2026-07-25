import requests

def get_http_info(host, port):
    scheme = "https" if port in (443, 8443) else "http"
    url = f"{scheme}://{host}"
    if port not in (80, 443):
        url += f":{port}"

    try:
        response = requests.get(url, timeout=5, allow_redirects=True)
    except requests.exceptions.RequestException:
        return None

    return {
        "status": response.status_code,
        "server": response.headers.get("Server", "unknown"),
        "final_url": response.url,
    }