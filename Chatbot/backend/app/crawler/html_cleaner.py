

from bs4 import BeautifulSoup
import re


class HTMLCleaner:
    """
    Cleans raw HTML content by removing irrelevant sections
    like headers, footers, navigation menus, ads, and duplicates.
    """

    def __init__(self):
        pass

    def clean(self, html: str) -> str:
        soup = BeautifulSoup(html, "html.parser")

        # Remove common non-content tags
        for tag in soup([
            "header",
            "footer",
            "nav",
            "aside",
            "form",
            "script",
            "style",
            "noscript"
        ]):
            tag.decompose()

        # Remove elements by common ad / nav class or id patterns
        for element in soup.find_all(
            attrs={
                "class": re.compile(
                    "(nav|menu|footer|header|sidebar|ads|advert|promo)",
                    re.I
                )
            }
        ):
            element.decompose()

        for element in soup.find_all(
            attrs={
                "id": re.compile(
                    "(nav|menu|footer|header|sidebar|ads|advert|promo)",
                    re.I
                )
            }
        ):
            element.decompose()

        text = soup.get_text(separator=" ", strip=True)

        # Normalize whitespace
        text = re.sub(r"\s+", " ", text)

        return text