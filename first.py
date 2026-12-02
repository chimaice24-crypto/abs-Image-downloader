import argparse,sys,requests,os,bs4
from selenium import webdriver
from selenium.webdriver.common.by import By
print("logging in")
item=input("input images you want to download>> ").strip()
text={"text":item}
url="https://www.flickr.com/search/?"
res=requests.get(url,params=text)
elem=bs4.BeautifulSoup(res.text,"html.parser")
elem1=elem.select("div.main.search-photos-results img")
print(len(elem1))
if len(elem1) <1:
    print("try again")
    sys.exit()
count =0
os.makedirs("test_photos",exist_ok=True)
new_path=os.path.join(os.getcwd(),"test_photos")
input("should i?? ")
for i in range(len(elem1)):
    if count==5:
        break
    name=os.path.basename(elem1[i]["src"])
    print(f"downloading {name}")
    real_path=os.path.join(new_path,name)
    res=requests.get(f"https:{elem1[i]["src"]}")
    res.raise_for_status()
    with open(real_path,"wb") as f:
        for chunk in res.iter_content(100000):
            f.write(chunk)
    print("done")
    count+=1