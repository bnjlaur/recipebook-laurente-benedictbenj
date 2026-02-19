from django.db import models
from datetime import datetime
from django.urls import reverse


class Ingredient(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name 

class Recipe(models.Model):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('ledger:recipe_separate', args=[str(self.pk)])

class RecipeIngredient(models.Model):
    quantity = models.CharField(max_length=50)
    ingredient = models.ForeignKey(Ingredient, on_delete=models.CASCADE, related_name='recipe')
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name='ingredients')

    def __str__(self):
        return '{} of {}'.format(self.quantity, self.ingredient)
    
    @property # logic
    def is_needed(self):
        return self.quantity > 0
    
    class Meta:
        ordering = ['quantity']
        unique_together = ['recipe', 'ingredient'] 
        verbose_name = 'recipe ingredient'
        verbose_name_plural = 'recipe ingredients'