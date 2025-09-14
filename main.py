import requests
query=input("What type of news are you intreseted in today?")
api="1d2a669c9e704c94bb1e9561398d1077"
url=f"https://newsapi.org/v2/everything?q={query}&apiKey={api}"
r=requests.get(url)
data=r.json()
articles=data["articles"]
for article in articles:
    print(article["title"],article["url"])
    print("\n*****************\n")
