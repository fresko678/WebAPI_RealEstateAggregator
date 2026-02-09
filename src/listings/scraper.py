import requests
from bs4 import BeautifulSoup
from .models import Listing

BASE_URL = "https://www.lemasson-conseil.com"
SALE_URL = BASE_URL + "/vente/"

HEADERS = {"User-Agent": "Mozilla/5.0"}

def run_scraper(pages=2):
    for page in range(1, pages + 1):
        url = f"{SALE_URL}{page}"
        soup = BeautifulSoup(requests.get(url, headers=HEADERS).text, "html.parser")
        links = {
            BASE_URL + a["href"]
            for a in soup.select("article.property-listing-v2__container div.item__top-block a.item__title")
            if a.get("href")
        }

        for link in links:
            parse_listing(link)

def parse_listing(url):
    if Listing.objects.filter(link=url).exists():
        return

    soup = BeautifulSoup(requests.get(url, headers=HEADERS).text, "html.parser")

    title = soup.select_one("h1.title__content span.title__content-2")
    location = soup.select_one("h1.title__content span.title__content-1")
    price = soup.select_one("div.details span.details__price")
    description = soup.select_one("div.property-detail-v1__editorial-wrapper div.editorial__text")

    photos = [
        "https:" + a["href"]
        for a in soup.select("div.slider-img__swiper-slide a")
        if a.get("href")
    ]

    Listing.objects.create(
        title=title.text.strip(),
        price=price.text.strip() if price else "0",
        location=location.text.strip(),
        link=url,
        description=description.text.strip(),
        photos=photos,
    )

def delete_all():
    Listing.objects.all().delete()