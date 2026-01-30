

"""
API Client for communicating with backend services.
Currently uses mock responses.
This will be replaced with real HTTP calls once backend is ready.
"""

import time


def index_website(url: str) -> dict:
    """
    Mock API call to index a website.
    """
    if not url.startswith(("http://", "https://")):
        return {
            "success": False,
            "message": "Invalid URL"
        }

    # Simulate backend processing delay
    time.sleep(1)

    return {
        "success": True,
        "message": "Website indexed successfully"
    }


def ask_question(question: str) -> dict:
    """
    Mock API call to ask a question.
    """
    time.sleep(0.5)

    return {
        "success": True,
        "answer": (
            "This is a mock answer from the frontend API client. "
            "Once the backend is connected, this will return "
            "answers strictly based on the website content."
        )
    }