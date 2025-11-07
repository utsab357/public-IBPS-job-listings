import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

import os
import csv
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup
from django.core.management.base import BaseCommand
from django.conf import settings

class Command(BaseCommand):
    help = "Scrape IBPS public recruitment listings and save to data/ibps_jobs.csv"

    BASE_URL = "https://www.ibps.in"

    def handle(self, *args, **options):
        out_dir = os.path.join(settings.BASE_DIR, "data")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "ibps_jobs.csv")

        self.stdout.write("Fetching IBPS homepage...")
        resp = requests.get(self.BASE_URL, timeout=30, verify=False)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        jobs = []
        # Heuristics: links containing keywords seen on IBPS site
        selectors = [
            "a[href*='recruit']",
            "a[href*='Recruit']",
            "a[href*='notification']",
            "a[href*='Notification']",
            "a[href*='advertisement']",
            "a[href*='advertise']",
        ]

        seen = set()
        for sel in selectors:
            for a in soup.select(sel):
                title = a.get_text(strip=True)
                href = a.get("href") or ""
                if not title or not href or href.startswith("javascript"):
                    continue
                # normalize
                url = href if href.startswith("http") else urljoin(self.BASE_URL + "/", href.lstrip("/"))
                key = (title, url)
                if key in seen:
                    continue
                seen.add(key)

                jobs.append({
                    "Job Title": title,
                    "Location": "India",
                    "Post/Publish Date": "Not Specified",
                    "Detail Link": url,
                })

        # Write CSV
        with open(out_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["Job Title", "Location", "Post/Publish Date", "Detail Link"])
            writer.writeheader()
            writer.writerows(jobs)

        self.stdout.write(self.style.SUCCESS(f"Saved {len(jobs)} records to {out_path}"))
