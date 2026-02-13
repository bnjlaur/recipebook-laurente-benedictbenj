from django.urls import path
from .views import recipe_list, recipe_separate

urlpatterns = [
    path('recipes/list', recipe_list, name="recipe_list"),
    path('recipe/<int:recipe_id>', recipe_separate, name="recipe_separate"),
]

app_name = "ledger"
