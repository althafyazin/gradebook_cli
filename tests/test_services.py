
import requests
from unittest.mock import Mock

from gradebook.services import fetch


def test_fetch_success(monkeypatch):
    mock_response = Mock()

    mock_response.json.return_value = {
        "id": 3,
        "name": "Althaf",
    }

    mock_get = Mock(return_value=mock_response)

    monkeypatch.setattr(
        "gradebook.services.requests.get",
        mock_get,
    )

    result = fetch(3)

    assert result == {
        "id": 3,
        "name": "Althaf",
    }

    mock_get.assert_called_once_with(
        "https://jsonplaceholder.typicode.com/users/3",
        timeout=5,
    )


def test_fetch_timeout(monkeypatch):
    mock_get = Mock(
        side_effect=requests.exceptions.Timeout(
            "Request timed out"
        )
    )

    monkeypatch.setattr(
        "gradebook.services.requests.get",
        mock_get,
    )

    result = fetch(3)

    assert result is None


def test_fetch_connection_error(monkeypatch):
    mock_get = Mock(
        side_effect=requests.exceptions.ConnectionError(
            "Connection failed"
        )
    )

    monkeypatch.setattr(
        "gradebook.services.requests.get",
        mock_get,
    )

    result = fetch(3)

    assert result is None


def test_fetch_http_error(monkeypatch):
    mock_response = Mock()

    mock_response.raise_for_status.side_effect = (
        requests.exceptions.HTTPError("404 Not Found")
    )

    mock_get = Mock(return_value=mock_response)

    monkeypatch.setattr(
        "gradebook.services.requests.get",
        mock_get,
    )

    result = fetch(999)

    assert result is None


def test_fetch_request_exception(monkeypatch):
    mock_get = Mock(
        side_effect=requests.exceptions.RequestException(
            "Unexpected request error"
        )
    )

    monkeypatch.setattr(
        "gradebook.services.requests.get",
        mock_get,
    )

    result = fetch(3)

    assert result is None
