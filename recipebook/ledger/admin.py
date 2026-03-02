from django.contrib import admin
from .models import Recipe, Ingredient, RecipeIngredient, Profile
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin


class ProfileInLine(admin.StackedInline):
    model = Profile
    can_delete = False


class UserAdmin(BaseUserAdmin):
    inlines = [ProfileInLine,]


class RecipeIngredientInLine(admin.TabularInline):
    model = RecipeIngredient


class IngredientAdmin(admin.ModelAdmin):
    model = Ingredient
    inline = [RecipeIngredientInLine,]


class RecipeAdmin(admin.ModelAdmin):
    model = Recipe
    inline = [RecipeIngredientInLine,]


class RecipeIngredientAdmin(admin.ModelAdmin):
    model = RecipeIngredient
    search_fields = ('ingredient', 'recipe',)
    list_display = ('ingredient', 'recipe', 'quantity',)
    list_filter = ('quantity',)

    fieldsets = [
        ('Details', {
            'fields': [
                ('quantity', 'ingredient'), 'recipe'
            ]
        }),
    ]


admin.site.register(Ingredient, IngredientAdmin)
admin.site.register(Recipe, RecipeAdmin)
admin.site.register(RecipeIngredient, RecipeIngredientAdmin)
admin.site.unregister(User)
admin.site.register(User, UserAdmin)
