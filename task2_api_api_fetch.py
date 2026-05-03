import requests

try:
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        print("Total Posts:", len(data))

        posts = [p for p in data if p["userId"] == 1]

        for post in posts[:5]:
            print("\nTitle:", post["title"])
            print("Body:", post["body"])

    else:
        print("Failed with status:", response.status_code)

except requests.exceptions.RequestException as e:
    print("API Error:", e)
