#api_key="b2eaf14a87394ab284a519f682064a29"
'''
this is limited to US only.

'''
import requests
import time
response=requests.get("https://newsapi.org/v2/top-headlines?country=us&category=science&apiKey=b2eaf14a87394ab284a519f682064a29")
data=response.json()
article=data["articles"]
print("Hello and Welcome Guys to the NEWS OF THE HOUR")
print("This is your favourite anchor VIPUL SRIVASTAVA")
c=1
for i in article:
    title=i["title"]
    link=i["url"]
    print(f"{c}-{title}")
    print(f"link-{link}")
    print("\n","************","\n")
    c+=1
    time.sleep(5)
