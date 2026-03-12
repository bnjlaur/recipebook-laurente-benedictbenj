from django.db import models
from datetime import datetime
from django.contrib.auth.models import User
from django.core.validators import MinLengthValidator
from django.urls import reverse


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    short_bio = models.TextField(validators=[MinLengthValidator(256)])

    def __str__(self):
        return self.name


class Ingredient(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('ledger:ingredient_detail', args=[str(self.pk)])


class Recipe(models.Model):
    name = models.CharField(max_length=100)
    author = models.ForeignKey(
        Profile,
        on_delete=models.CASCADE,
        related_name='recipes',
        null=True,
        blank=True
    )
    created_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('ledger:recipe_separate', args=[str(self.pk)])


class RecipeImage(models.Model):
    img = models.ImageField(upload_to='images', null=False)
    img_description = models.CharField(max_length=255)
    img_recipe = models.ForeignKey(Recipe,
                                   on_delete=models.CASCADE,
                                   related_name='images')

    def get_absolute_url(self):
        return reverse('ledger:recipe_separate',
                       args=[str(self.img_recipe.pk)])


class RecipeIngredient(models.Model):
    quantity = models.CharField(max_length=50)
    ingredient = models.ForeignKey(
        Ingredient,
        on_delete=models.CASCADE,
        related_name='recipe'
    )
    recipe = models.ForeignKey(
        Recipe,
        on_delete=models.CASCADE,
        related_name='ingredients')

    def __str__(self):
        return '{} - {}'.format(self.ingredient, self.quantity)

    @property
    def is_needed(self):
        return self.quantity > 0

    class Meta:
        ordering = ['quantity']
        unique_together = ['recipe', 'ingredient']
        verbose_name = 'recipe ingredient'
        verbose_name_plural = 'recipe ingredients'
