from django.db import models

# Create your models here.
class Movies(models.Model):
	movie_image = models.CharField(max_length=255)
	movie_link = models.CharField(max_length=255)
	movie_title = models.CharField(max_length=255,unique=True)
	movie_type = models.CharField(max_length=15)
	movie_subscription = models.CharField(max_length=5)
	movie_platform = models.CharField(max_length=255)

	def __str__(self):
		return self.movie_title
