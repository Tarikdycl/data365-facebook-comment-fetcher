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



def make_post_request(profile_id):
    try:
        url = "https://api.data365.co/v1.1/facebook/profile/{profile_id}/update"

        params = {
                "access_token" : API_KEY,
                "load_comments" : True,
                "max_comments" : 20,
                "max_posts"  : 20
        }

        response = requests.post(url, params = params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"❌ Error during POST request: {e}")
        return None


def make_get_request(profile_id):
    try:
        url= f"https://api.data365.co/v1.1/facebook/profile/{profile_id}/update"
        params = {"access_token": API_KEY,
       "load_feed_posts":True,
        "load_comments": True,
        'max_comments': 20,
        'max_posts':20 
    }
        response = requests.get(url, params = params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error during get request")



def post_id_finder(profile_id):
    
    section = "feed"
    url = f"https://api.data365.co/v1.1/facebook/profile/{profile_id}/{section}/posts"
    params = {
        "access_token": API_KEY,
    }

    data = requests.get(url,params = params)
    data = data.json()
    items = data.get('data').get('items')

    ids = []
    for post in items:
        ids.append(post.get('id'))

    return ids



