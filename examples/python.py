import os

from crawlora_luma import LumaClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with LumaClient(api_key=api_key) as client:
    categories = client.categories()
    print('categories', categories)
    places = client.places(latitude=40.7128, longitude=-74.006)
    print('places', places)
