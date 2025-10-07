from urllib.request import urlopen
from urllib.error import HTTPError
from bs4 import BeautifulSoup

def span_Tag(url):
    try:
        html = urlopen(url)
    except HTTPError as e:
        return None
    try:
        bs = BeautifulSoup(html.read(),'html.parser')
        tag_list = bs.find_all('a')
    except AttributeError as e:
        return None
    return tag_list

tag_list = span_Tag('https://www.dawn.com/news/1892128/5-dead-10-injured-as-van-trailer-collide-in-sindhs-shaheed-benazirabad-district')
if tag_list is None:
    print('NO anchor tags')
else:
    for item in tag_list:
        print(item.get_text())