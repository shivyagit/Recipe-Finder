import requests

# Spoonacular API Key (replace with your actual key)
SPOONACULAR_API_KEY = "e158b3fabc854265a8f588b8d8ff3792"

def get_recipes(ingredients):
    """Fetch recipes from Spoonacular based on user input ingredients."""
    ingredients_str = ",".join(ingredients)
    
    # Construct the API request URL using the variable SPOONACULAR_API_KEY
    url = f"https://api.spoonacular.com/recipes/findByIngredients?ingredients={ingredients_str}&number=5&apiKey={SPOONACULAR_API_KEY}"

    # Make the API request
    response = requests.get(url)
    
    # Debugging: Print the raw response for inspection
    print(f"Status Code: {response.status_code}")
    recipes = response.json()
    print(f"Response: {recipes}")  # Print the entire recipe response
    
    if response.status_code == 200:
        if not recipes:  # If no recipes found
            return "No recipes found for the given ingredients. Try different ones."
        
        # Return recipe titles and handle missing sourceUrl
        return [(recipe['title'], recipe.get('sourceUrl', 'No URL available'), recipe.get('image', 'No image available')) for recipe in recipes]
    else:
        return "Error fetching recipes. Please try again later."

# For testing purposes, you can test the function with a sample input
if __name__ == "__main__":
    sample_ingredients = ["tomato", "cheese", "bread"]
    recipes = get_recipes(sample_ingredients)
    print(recipes)
