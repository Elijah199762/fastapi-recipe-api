Recipe API (FastAPI)

This is a simple recipe API built with FastAPI. It’s designed as a small practice project for learning how to build CRUD endpoints, work with request bodies, and handle routing in FastAPI. You can add recipes, fetch them, update them with an ID system, search by cuisine or difficulty, and delete entries.

Features

Add new recipes

Get all recipes

Fetch a recipe by ID

Search by cuisine or difficulty

Update a recipe

Delete a recipe

In memory data store for quick testing

How It Works

Recipes are stored in a basic Python list. Each recipe has an ID, name, ingredients, prep time, difficulty, and cuisine type. The API exposes endpoints for creating, reading, updating, and deleting these items. It’s beginner friendly and easy to extend.

Running the Project

Make sure FastAPI and Uvicorn are installed:

pip install fastapi uvicorn


Run the app:

uvicorn main:app --reload


Visit the interactive docs in your browser:

http://127.0.0.1:8000/docs

Example Endpoints

GET /recipes

POST /recipes

GET /recipes/{recipe_id}

GET /recipes/search?cuisine=italian

PUT /recipes/update_recipe/{recipe_id}

DELETE /recipes/{recipe_name}

Notes

This project uses simple in memory storage so everything resets when the server restarts. It’s meant for practice and can be expanded with a database, authentication, or Pydantic models later on.
