from django.shortcuts import render
from django.http import JsonResponse
import json, requests
from bs4 import BeautifulSoup
from home import models

URL_P = 'https://www.primevideo.com/search?ie=UTF8&ref_=atv_nb_sug&phrase=Pokemon'
URL_U = 'https://uflix.cc/search?keyword='

# Create your views here.

def movies(request):
    #   take 20 movies from db
    movie = models.Movies.objects.all().values()[:20]
    return render(request, 'index.html',{'movies':movie if movie else 0})

def prime(name):
    #   Store all scrapied movie
    response = requests.get(URL_P + name.replace(" ","%20"))
    #   check status
    if response.status_code == 200:
        sope = BeautifulSoup(response.text,'html.parser')
        #   scraping 20 movie
        a = sope.find_all("article",class_='ulDoOY I3vXhO ae7h_p')[:20]
        for i in range(0,len(a)):
            image = a[i].find('img',class_='dJLfVG X6Hqju znZ24z')
            image = image['src'] if image else "no preview"
            title = a[i].get('data-card-title')
            free_paid = "Paid" if a[i].find("svg") else "Free"
            type = a[i].get('data-card-entity-type')
            anchor = a[i].find("a", href=True)
            if anchor is None:
                continue
            link = anchor['href']
            link = f"https://www.primevideo.com{link}"
            #	compare if movie in db then go to next elif saving in db
            models.Movies.objects.get_or_create(movie_title = title,
            defaults =
            {
                'movie_image': image,
                'movie_link': link,
                'movie_type' : type,
                'movie_subscription' : free_paid,
                'movie_platform' :"prime"
            })


def uflx(name):
    #   Store all scrapied movie
    response = requests.get(URL_U + name.replace(" ","+"))
    #   check status
    if response.status_code == 200:
        sope = BeautifulSoup(response.text,'html.parser')
        #   scraping 20 movie
        a = sope.find_all("div",class_='col-lg-2')
        for i in range(0,len(a)):
            image = a[i].find('img',class_='img-fluid rounded-1 ls-is-cached lazyloaded')
            image = f'https://uflix.cc{image['src']}' if image else "no preview"
            title = a[i].find('h3',class_='title').get_text()    # type: ignore
            free_paid = "Free"
            type = a[i].find('li',class_='list-inline-item').get_text(strip=True)    # type: ignore
            anchor = a[i].find("a", href=True)
            if anchor is None:
                continue
            link = anchor['href']
            link = f"https://uflix.cc/{link}"

            #	compare if movie in db then go to next elif saving in db
            models.Movies.objects.get_or_create(movie_title = title,
            defaults =
            {
                'movie_image': image,
                'movie_link': link,
                'movie_type' : type,
                'movie_subscription' : free_paid,
                'movie_platform' :"Uflx"
            })


def search(request):

    #   take request form Frontend
    if request.method == 'POST':

        #   store in movie_name
        data = json.loads(request.body)
        movie_name = data.get('movie_name')
        print("Movie:", movie_name)

        #   Find in data base and store in movie
        movie = models.Movies.objects.filter(
            movie_title__icontains=movie_name
        ).values()

        #   If not found in db then
        if movie:
            return JsonResponse({
                'statuscode': '200',
                'data': 'found in Database',
                'movies': list(movie)
            })
        else:
            #   search in prime and take 20 result also store all movies in db
            prime(movie_name)
            uflx(movie_name)

            #   again search in db
            movie = models.Movies.objects.filter(movie_title__icontains=movie_name).values()

        #   return to frontend
        return JsonResponse({
            'statuscode': '200',
            'data': 'found by scraping',
            'movies': list(movie)
        })


    return JsonResponse({
        'statuscode': '405',
        'data': 'POST required'
    }, status=405)