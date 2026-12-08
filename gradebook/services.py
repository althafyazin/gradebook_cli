
import logging

import requests


logger = logging.getLogger(__name__)


def fetch(trainee_id: int) -> dict | None:
    try:
        url = f"https://jsonplaceholder.typicode.com/users/{trainee_id}"

        response = requests.get(url, timeout=5)
        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout as error:
        logger.warning("Request timed out: %s", error)

    except requests.exceptions.ConnectionError as error:
        logger.warning("Connection failed: %s", error)

    except requests.exceptions.HTTPError as error:
        logger.warning("HTTP error occurred: %s", error)

    except requests.exceptions.RequestException as error:
        logger.warning("Request failed: %s", error)

    return None
