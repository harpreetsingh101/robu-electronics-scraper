import requests

url = "https://robu.in/product-category/smartelex-sensors/"

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/142.0.0.0 Safari/537.36"
    )
}

response = requests.get(
    url,
    headers=headers,
    timeout=30
)

print("STATUS:", response.status_code)

print("FINAL URL:")
print(response.url)

print("\nCONTENT LENGTH:")
print(len(response.text))

print("\nTITLE CHECK:")

if "<title>" in response.text.lower():
    start = response.text.lower().find("<title>")
    end = response.text.lower().find("</title>")

    print(
        response.text[start + 7:end]
    )

print("\nPRODUCT OCCURRENCES:")
print(
    response.text.lower().count("/product/")
)

print("\nCLOUDFLARE:")
print(
    "cloudflare" in response.text.lower()
)