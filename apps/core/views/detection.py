import cv2
from django.contrib.auth.decorators import login_required
from django.core.files.storage import default_storage
from django.shortcuts import render
from ultralytics import YOLO

from apps.core.models import Ingredient


@login_required
def upload_image(request):
    data = {
        "title": "Subir Imagen",
        "title1": "Procesar Imagen",
    }
    if request.method == "POST" and request.FILES.get("image"):
        try:
            image_file = request.FILES["image"]
            image_path = default_storage.save("tmp/" + image_file.name, image_file)
            image_full_path = default_storage.path(image_path)
            image_url = default_storage.url(image_path)

            img = cv2.imread(image_full_path)

            img = cv2.resize(img, (640, 640))

            model = YOLO("models_detection/best40.pt")

            model2 = YOLO("models_detection/best30.pt")

            model3 = YOLO("models_detection/best20.pt")

            results = model(img, conf=0.16)

            results2 = model2(img, conf=0.10)

            results3 = model3(img, conf=0.050)

            ingredients = set()

            for result in results:
                for obj in result.boxes:
                    ingredient = Ingredient.objects.filter(
                        id_class=int(obj.cls), state=True
                    ).first()
                    if ingredient:
                        label = ingredient.ingredient_name
                        ingredients.add(label)

            for result in results2:
                for obj in result.boxes:
                    ingredient = Ingredient.objects.filter(
                        id_class=int(obj.cls), state=True
                    ).first()
                    if ingredient:
                        label = ingredient.ingredient_name
                        ingredients.add(label)

            for result in results3:
                for obj in result.boxes:
                    ingredient = Ingredient.objects.filter(
                        id_class=int(obj.cls), state=True
                    ).first()
                    if ingredient:
                        label = ingredient.ingredient_name
                        ingredients.add(label)

            all_ingredients = (
                Ingredient.objects.filter(state=True)
                .values("ingredient_name")
                .order_by("ingredient_name")
            )

            data["results"] = list(ingredients)
            data["image_url"] = image_url
            data["all_ingredients"] = list(all_ingredients)
        except Exception as e:
            data["error"] = str(e)
        return render(request, "pages/detection/object_capture.html", data)

    return render(request, "pages/detection/object_capture.html", data)
