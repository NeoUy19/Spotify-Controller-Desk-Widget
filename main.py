from dotenv import load_dotenv
import os
import base64
from requests import post
import json
load_dotenv()

client_id = os.getenv("CLIENT_ID")
client_secret = os.getenv("CLIENT_SECRET")



def get_token(): #create a function that gets the token
    auth_string = client_id + ":" + client_secret #creates the authorization string concatinating to client_secret
    auth_bytes = auth_string.encode("utf-8")
    auth_base64 = str(base64.b64encode(auth_bytes), "utf-8") #encode authorization string

    url = "https://accounts.spotify.com/api/token"
    headers= {
        "Authorization": "Basic " + auth_base64, #sending in authorization data
        "Content-Type": "application/x-www-form-urlencoded"
    }

    data = {"grant_type": "client_credentials"}
    result = post(url,headers=headers, data=data)
    json_result = json.loads(result.content) #load from result
    token = json_result["access_token"]
    return token

def get_auth_header(token):
    return {"Authorization": "Bearer " + token}


token = get_token()