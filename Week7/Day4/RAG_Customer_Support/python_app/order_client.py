
import requests

API_URL = "http://127.0.0.1:3000"

def get_order(order_id, user_id="demo-user-1"):
    try:
        response = requests.get(
            f"{API_URL}/orders/{order_id}",
            headers={"X-User-Id": user_id},
            timeout=5
        )

        if response.status_code == 404:
            return {"error": "order_unavailable"}

        response.raise_for_status()
        return response.json()

    except requests.RequestException:
        return {"error": "order_api_unavailable"}