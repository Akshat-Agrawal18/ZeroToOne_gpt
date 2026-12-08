import httpx
from selectolax.lexbor import LexborHTMLParser

url = "https://books.toscrape.com/"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Upgrade-Insecure-Requests": "1",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "none",
    "Sec-Fetch-User": "?1",
}

resp = httpx.get(url, headers=headers, timeout=15)
print("----------Working----------" if resp.status_code == 200 else ("----------Not Working----------\n"
"Error:"+str(resp.status_code)))
html = LexborHTMLParser(resp.text)

def get_title():
    title = html.css_first("title")
    print(title.text(strip=True) if title else "No title")

products = html.css('ol.row li')
# print(products)
for product in products:
    print(type(product.css_first(".product_pod").text()))
# print(type(products))