#!/home/hamza/hamza/hamza_codes/hamza_venv/bin/python3
import urllib.request, json
import requests
from bs4 import BeautifulSoup
import pickle
import pandas as pd

# url = 'https://books.toscrape.com/catalogue/page-{}.html'

# soups_list = []
# for i in range(1, 11, 1):
# 	c_url = url.format(i)
# 	print('Retrieving', c_url)
# 	soup = BeautifulSoup(requests.get(c_url).text, "html.parser")
# 	soups_list.append(soup)
# pickle.dump(soups_list, open("pages.pkl", 'wb'))

pages = pickle.load(open("pages.pkl", 'rb'))

# items = []
# items_done = 0
# for page in pages:
# 	section = page.find("section")
# 	for item in section.select("li", {"class" : "col-xs-6 col-sm-4 col-md-3 col-lg-3"}): # page.select/page() will return a list, as apposed to page.find
# 		print(items_done, len(items), end=", ", flush=True)
# 		try:
# 			title = item.find("h3").find("a")['title']
# 			link = item.find("a")['href']
# 			link = f"https://books.toscrape.com/catalogue/{link}"
# 			item_page = BeautifulSoup(requests.get(link).text, "html.parser")
# 			items.append([item_page, title, link])
# 		except:
# 			pass
# 		items_done += 1
# pickle.dump(items, open("items.pkl", "wb"))


items = pickle.load(open("items.pkl", "rb"))
list_of_dicts = []
for e, i in enumerate(items):
	item, title, link = i
	rating = " ".join(item.find("p")['class'])
	price = item.find("p", {"class" : "price_color"}).text
	dict_ = {}
	link = item.find("div", {"class" : "item active"}).find("img")['src']
	dict_['picture_link'] = 'https://books.toscrape.com/' + link.split('./')[-1]

	xx = item.select("article", {"class" : "product_page"})
	length = 0
	discription = ''
	found = False
	for aa in xx:
		for p in aa.select("p"):	
			p = p.text.strip()
			if len(p) > length:
				length = len(p)
				discription = p
			if p.endswith('...more'):
				discription = p
				found = True
		if found:
			break
	dict_['description'] = discription
	aa = item.find("article", {"class" : "product_page"}).select("table", {"class":"table table-striped"})[0]("tr")
	for i in aa:
		dict_[i.find('th').text] = i.find("td").text.strip()
	dict_["title"] = title
	dict_["link"] = link
	list_of_dicts.append(dict_)

pickle.dump(list_of_dicts, open("list_of_dicts.pkl", 'wb'))

list_of_dicts = pickle.load(open("list_of_dicts.pkl", 'rb'))
df = pd.DataFrame(list_of_dicts)
df.to_csv("list_of_dicts.csv", index=False)
