import time

import openai
from decouple import config
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.views.decorators.csrf import csrf_exempt

openai.api_key = config("OPENAI_API_KEY")


@login_required
@csrf_exempt
def generate_recipe(request):
    if request.method == "POST":
        recipe_name = request.POST.get("selected_recipe", "")
        image_url = request.POST.get("image_url", "")
        meal_type = request.POST.get("meal_type", "")
        ingredients = request.POST.get("ingredients", "").split(",")
        recipe = get_openai_response(ingredients, meal_type, recipe_name)
        recipe_steps = recipe.split("\n") if recipe else []
        return render(
            request,
            "pages/recipes/recipes.html",
            {
                "recipe_steps": recipe_steps,
                "ingredients": ingredients,
                "image_url": image_url,
                "meal_type": meal_type,
                "recipe_name": recipe_name,
            },
        )
    return redirect("object_detect")


@login_required
@csrf_exempt
def names_recipe(request):
    if request.method == "POST":
        ingredients = request.POST.get("ingredients", "").split(",")
        image_url = request.POST.get("image_url", "")
        meal_type = request.POST.get("meal_type", "")

        ingredients = list(
            set(ingredient.strip() for ingredient in ingredients if ingredient.strip())
        )

        if not ingredients or len(ingredients) < 2 or ingredients == [""]:
            messages.error(
                request,
                "Por favor, añade al menos dos ingredientes antes de generar las recetas.",
            )
            return redirect("object_detect")

        recipe_names = generate_recipe_names(ingredients, meal_type)
        return render(
            request,
            "pages/recipes/names_recipe.html",
            {
                "recipe_names": recipe_names,
                "ingredients": ingredients,
                "image_url": image_url,
                "meal_type": meal_type,
            },
        )
    return redirect("object_detect")


def get_openai_response(ingredients, meal_type, recipe_name, retries=5):
    prompt = f"Genera una receta de {recipe_name} que sea tipo {meal_type} detallada usando los siguientes ingredientes: {', '.join(ingredients)}. No menciones los ingredientes ni el nombre de la receta en la respuesta, solo proporciona los pasos de la receta."
    for _ in range(retries):
        try:
            response = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": "Eres un asistente de cocina útil que se limita a dar recetas de cocina.",
                    },
                    {"role": "user", "content": prompt},
                ],
            )
            return response["choices"][0]["message"]["content"].strip()

        except openai.error.RateLimitError:
            time.sleep(2 ** (5 - retries))
            retries -= 1

        except openai.error.OpenAIError as e:
            return None, f"Error en la solicitud: {e}"

    return (
        None,
        "No se pudo generar la receta en este momento debido a un límite de tasa excedido.",
    )


def generate_recipe_names(ingredients, meal_type, retries=5):
    prompt = f"Genera 10 nombres de recetas de {meal_type} usando los siguientes ingredientes: {', '.join(ingredients)}. Solo proporciona los nombres de las recetas, separados por comas y nunca enumeres las recetas"
    for _ in range(retries):
        try:
            response = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": "Eres un asistente de cocina útil que se limita a dar nombres de recetas de cocina.",
                    },
                    {"role": "user", "content": prompt},
                ],
            )
            return response["choices"][0]["message"]["content"].strip().split(", ")

        except openai.error.RateLimitError:
            time.sleep(2 ** (5 - retries))
            retries -= 1

        except openai.error.OpenAIError as e:
            return None, f"Error en la solicitud: {e}"

    return (
        None,
        "No se pudo generar las recetas en este momento debido a un límite de tasa excedido.",
    )
