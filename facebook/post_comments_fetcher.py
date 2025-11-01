from nt import access
import os
from socket import herror
import requests
import json
from dotenv import load_dotenv

env_path = os.path.join(os.path.dirname(__file__),"..",'.env')
load_dotenv(dotenv_path=env_path)

API_KEY = os.getenv("API_KEY")

BASE_URL = "https://api.data365.co/v1.1"



def comments_fetcher(id,profile_id):

    for post_id in id:
        url = f"https://api.data365.co/v1.1/facebook/post/{post_id}/update"
        params = {
            "access_token": API_KEY,
            "profile_id" : profile_id,
            'post_id': post_id
        }
        r = requests.post(url,params = params)
        print(r)
        
        url = f"https://api.data365.co/v1.1/facebook/post/{post_id}/comments"
        params = {
            "access_token": API_KEY,
            "profile_id" : profile_id,
            'post_id': post_id,
            "max_page_size": 3
        }
        c = requests.get(url, params = params)
        print(c)

        comments = c.json()
        items = comments.get('data', {}).get('items', [])

        for c in items:
            print(c.get("text"))
