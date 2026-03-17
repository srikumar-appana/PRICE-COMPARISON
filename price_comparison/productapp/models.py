from django.db import models

class SearchHistory(models.Model):
    product_name = models.CharField(max_length=200)
    search_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.product_name