from connector import message_build
from dotenv import load_dotenv
import os
import requests
load_dotenv()

TEAMS_WEBHOOK = os.environ["TEAMS_WEBHOOK"]

def send_to_teams(alert):

    msg = message_build(alert)

    requests.post(
        TEAMS_WEBHOOK,
        json=msg
    )