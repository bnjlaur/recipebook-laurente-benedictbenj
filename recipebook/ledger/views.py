from django.shortcuts import render
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import *


class RecipeListView(ListView):
    model = Recipe
    template_name = "ledger/recipe_list.html"


class RecipeDetailView(LoginRequiredMixin, DetailView):
    model = Recipe
    template_name = "ledger/recipe_separate.html"


class RecipeCreateView(LoginRequiredMixin, CreateView):
    model = Recipe
    template_name = "ledger/recipe_add.html"
    fields = ['name', 'author']


class RecipeImageCreateView(LoginRequiredMixin, CreateView):
    model = RecipeImage
    template_name = "ledger/recipe_add_image.html"
    fields = ['img', 'img_description']

    def get_success_url(self):
        return reverse_lazy('ledger:recipe_separate',
                            kwargs={'pk': self.kwargs['pk']})

    def form_valid(self, form):
        recipe = Recipe.objects.get(pk=self.kwargs['pk'])
        form.instance.img_recipe = recipe
        return super().form_valid(form)
