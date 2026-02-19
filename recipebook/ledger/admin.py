from django.contrib import admin
from .models import Recipe, Ingredient, RecipeIngredient

class RecipeIngredientInLine(admin.TabularInline):
    model =  RecipeIngredient

class IngredientAdmin(admin.ModelAdmin):
    model = Ingredient
    inline = [RecipeIngredientInLine,]

class RecipeAdmin(admin.ModelAdmin):
    model = Recipe
    inline = [RecipeIngredientInLine,]

class RecipeIngredientAdmin(admin.ModelAdmin):
    model = RecipeIngredient

    search_fields = ('ingredient','recipe',)
    list_display = ('ingredient', 'recipe', 'quantity',)
    list_filter = ('quantity',)

    fieldsets = [
        ('Details', {
            'fields':[
                ('quantity', 'ingredient'), 'recipe'
            ]
        }),
    ]
    
admin.site.register(Ingredient, IngredientAdmin)
admin.site.register(Recipe, RecipeAdmin)
admin.site.register(RecipeIngredient, RecipeIngredientAdmin)