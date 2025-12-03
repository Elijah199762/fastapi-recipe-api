from fastapi import FastAPI, Body

app = FastAPI()


RECIPES = [
    {
        "id": 1,
        "name": "Spaghetti Carbonara",
        "ingredients": ["pasta", "eggs", "bacon", "parmesan"],
        "prep_time": 30,  # minutes
        "difficulty": "medium",
        "cuisine": "italian",
    }
]


@app.get("/recipes")
async def get_all_recipes():
    return RECIPES


recipe_id_counter = 2


@app.post("/recipes/create_recipe")
async def create_new_recipe(new_recipe: dict = Body()):
    global recipe_id_counter
    recipe = {
        "id": recipe_id_counter,
        "name": new_recipe.get("name"),
        "ingredients": new_recipe.get("ingredients"),
        "prep_time": new_recipe.get("prep_time"),
        "difficulty": new_recipe.get("difficulty"),
        "cuisine": new_recipe.get("cuisine"),
    }

    RECIPES.append(recipe)
    recipe_id_counter += 1
    return recipe


@app.get("/recipes/{recipe_by_id}")
async def get_recipe(recipe_id: int):
    for recipe in RECIPES:
        if recipe.get("id") == recipe_id:
            return recipe


@app.get("/recipes/")
async def get_by_cuisine(recipe_cuisine: str):
    recipe_to_return = []
    for recipe in RECIPES:
        if recipe.get("cuisine").casefold() == recipe_cuisine.casefold():
            recipe_to_return.append(recipe)
    return recipe_to_return


@app.get("/recipes/")
async def get_by_difficulty(by_difficulty: str):
    recipe_to_return = []
    for recipe in RECIPES:
        if recipe.get("difficulty").casefold() == by_difficulty.casefold():
            recipe_to_return.append(recipe)
    return recipe_to_return


@app.put("/recipes/update_recipe")
async def update_recipe(updated_recipe=Body()):
    for i in range(len(RECIPES)):
        if RECIPES[i].get("id") == updated_recipe.get("id"):
            RECIPES[i] = updated_recipe
    return updated_recipe


@app.delete("/recipes/delete_recipe/{recipe_name}")
async def delete_recipe(recipe_name: str):
    for i in range(len(RECIPES)):
        if RECIPES[i].get("name").casefold() == recipe_name.casefold():
            RECIPES.pop(i)
            break
    return {"detail": f"{recipe_name} deleted successfully"}
