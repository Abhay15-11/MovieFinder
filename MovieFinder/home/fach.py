import requests, json
from bs4 import BeautifulSoup

URL_P = f'https://www.primevideo.com/search?ie=UTF8&ref_=atv_nb_sug&phrase='

def prime(name):
	list = []
	response = requests.get(URL_P + name)
	if response.status_code == 200:
		sope = BeautifulSoup(response.text,'html.parser')
		a = sope.find_all("article",class_='ulDoOY I3vXhO ae7h_p')
		print(len(a),"article founded",end="\n")
		for i in range(0,5):
			image = a[i].find('img',class_='dJLfVG X6Hqju znZ24z')
			image = image['src'] if image else "no preview"
			index = a[i].get('data-card-position')
			title = a[i].get('data-card-title')
			free_paid = "paid" if a[i].find("svg") else "free"
			type = a[i].get('data-card-entity-type')
			anchor = a[i].find("a", href=True)
			if anchor is None:
				continue
			link = anchor['href']
			di = {
				'image':image,
				'index':index,
				'title':title,
				'subscription':free_paid,
				'type':type,
				'link':link
			}
			list.append(di)
	return list

if __name__ == "__main__":
	pass