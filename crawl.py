from urllib.parse import urlparse, urlunparse

def normalize_url(url):
    """
    Normalize a URL by removing fragments and query parameters.
    """

    parsed_url = urlparse(url)
    # print(f"Parsed URL: {parsed_url}")  # Debugging statement to show the parsed URL components
    normalized_url = urlunparse(('', parsed_url.netloc, parsed_url.path, '', '', ''))
    return normalized_url[2:].strip("/").lower()  # Remove the leading '//' and trailing '/' from the normalized URL

