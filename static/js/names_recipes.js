function selectRecipe(recipeName) {
    var input = document.getElementById('selected_recipe');
    input.value = recipeName;

    if (recipeName) {
        document.getElementById('loadingOverlay').style.display = 'flex';

        setTimeout(function() {
            document.getElementById('generate-recipe-form').submit();
        }, 500);
    } else {
        alert("Por favor, selecciona un nombre de receta.");
    }
}