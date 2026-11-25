import csv
import filecmp
import json
from collections import Counter, defaultdict
import logging
from urllib import response
from urllib.parse import urljoin, urlparse

import requests as req
import os
from dotenv import load_dotenv
import mimetypes
from lista_link import deserialize_json
import urllib3
import re
from pathlib import Path
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

load_dotenv()

token = os.getenv("STRAPI_API_TOKEN_TEST", "")
strapi_url = os.getenv("STRAPI_BASE_URL_TEST", "")
ssl_verify = os.getenv("STRAPI_SSL_VERIFY", "false").lower() == "true"
image_source_base_url = os.getenv("IMAGE_SOURCE_BASE_URL", "")
proxy = {
    "http": "",
    "https": ""
    }
headers = {
        'Authorization': 'Bearer ' + token,
        'Content-Type': 'application/json',
        #'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
    }

logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO"),
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

def main() -> None:
    url = strapi_url + 'bulk-insert/comandi'
    data = deserialize_json('comandi.json')
    try:
        response = req.post(url, json={'data': data}, headers=headers)
        response.raise_for_status()
        print(response.status_code)
    except req.RequestException as e:
        print(f"Error: {e.response.text}")

if __name__ == "__main__":
    main()