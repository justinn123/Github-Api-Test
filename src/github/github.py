from typer import Argument
from typing_extensions import Annotated
from datetime import datetime

import json
import requests

def github(
    username: Annotated[str, Argument(help="The username of the person you want github data on")] = "justinn123",
):
    url = f"https://api.github.com/users/{username}/events"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 404:
            print("Could not find user. Please check that this user exists.")
            return

        response.raise_for_status()

        events = response.json()
        result = []
        
        if (not events):
            print("You dont have an activity, go work on something lol")
        
        for event in events:
            result.append(f"{event["type"]} | {event["repo"]["name"]} | {event["created_at"]}\n")

        print("".join(result))
    except requests.exceptions.RequestException as e:
        print(f"Error fetching GitHub activity: {e}")