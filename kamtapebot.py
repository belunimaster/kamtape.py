import requests
import os
from rich import print

async def run(agent_username, agent_email, agent_passwword, agent_gender, agent_country, agent_m, agent_d, agent_y, agent_captcha):
  url = "https://www.kamtape.com/signup"
  payload = {
    "email": agent_email,
    "username": agent_username,
    "password": agent_password,
    "password2": agent_password,
    "gender": agent_gender,
    "birthday_mon": agent_m,
    "birthday_day": agent_d,
    "birthday_yr": agent_y,
  }
  response = requests.post(url, json=payload, timeout=10)
  print("[blue]INFO:[/blue] [purple]kamtape.client[purple]: Creating account")

  if response.ok:
    print("[blue]INFO:[/blue] [purple]kamtape.client[purple]: Successfully created account")
  elif response.status_code == 429:
    wait_time = int(response.headers.get("Retry-After", 2 ** attempt))
    print(f"[yellow]WARNING:[/yellow] [purple]kamtape.client[purple]: We are getting rate limited, reconnecting in {wait_time}.")
  else:
    print("[red]ERROR:[/red] [purple]kamtape.client[purple]: Account creation failed")
    raise error
