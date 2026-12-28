import os

from crawlora_ikea import IKEAClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with IKEAClient(api_key=api_key) as client:
    search = client.search(q='desk')
    print('search', search)
    categories = client.categories()
    print('categories', categories)
