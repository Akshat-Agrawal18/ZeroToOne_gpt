import httpx
from selectolax.lexbor import LexborHTMLParser

url = "https://www.amazon.com/s?k=beauty+and+personal+care&rh=n%3A3760911&s=beauty&ds=v1%3Age3EU%2FLbea9a%2Bjt2rQDcZgHxVXWk00w%2B7Wv%2BvLGnyOI&_encoding=UTF8"
headers ={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36"}

resp = httpx.get(url, headers=headers)
html = LexborHTMLParser(resp.text)

def get_title():
    print(html.css_first("title"))