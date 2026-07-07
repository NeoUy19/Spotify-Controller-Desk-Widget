from dotenv import load_dotenv
import os
import base64
from requests import post
import json
import urllib.parse
import webbrowser
load_dotenv()

client_id = os.getenv("CLIENT_ID")
client_secret = os.getenv("CLIENT_SECRET")
redirect_uri = os.getenv("REDIRECT_URI")

auth_url = 'https://accounts.spotify.com/authorize'


#Sends user to Spotify log in an approve
def login():
    scope = 'user-read-playback-state user-read-currently-playing user-modify-playback-state app-remote-control' #specific permissions

    params = {
        'client_id': client_id,
        'response_type': 'code',
        'scope' : scope,
        'redirect_uri': redirect_uri,
        'show_dialog': False
    }

    full_auth_url = f"{auth_url}?{urllib.parse.urlencode(params)}" 
    return webbrowser.open(full_auth_url) #Send to the spotify browser to grant perms

#Authorization to token
def get_token(code):
    auth_string = client_id + ":" + client_secret #creates the authorization string concatinating to client_secret
    auth_bytes = auth_string.encode("utf-8")
    auth_base64 = str(base64.b64encode(auth_bytes), "utf-8") #encode authorization string

    url = "https://accounts.spotify.com/api/token"
    headers= {
        "Authorization": "Basic " + auth_base64, #sending in authorization data
        "Content-Type": "application/x-www-form-urlencoded"
    }

    data = {
    "grant_type": "authorization_code",
    "code": code,
    "redirect_uri": redirect_uri
    }
    result = post(url, headers=headers, data=data)
    json_result = json.loads(result.content)
    return json_result

def get_auth_header(token):
    return {"Authorization": "Bearer " + token}



if __name__ ==  "__main__":
    login()
    code = input("Paste the code from browser URL")
    tokens = get_token(code)
    print("Access token:", tokens["access_token"])
    print("Refresh token:", tokens["refresh_token"])