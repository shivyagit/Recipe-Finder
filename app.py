import streamlit as st
from main import get_recipes  # Importing the function from main.py

# App title
st.title("Shivya's Recipe Finder🍎🥦")

# Input Section
st.header("Enter Ingredients You Have")
user_input = st.text_input("Ingredients (comma-separated):", "")

# Handle the button click to fetch recipes
if st.button("Find Recipes"):
    if user_input.strip():
        # Clean and format the input ingredients
        ingredients = [item.strip().lower() for item in user_input.split(",")]
        
        # Fetch recipes based on the ingredients
        recipes = get_recipes(ingredients)
        
        if isinstance(recipes, list):  # If recipes are found
            st.success("Here are some recipe suggestions:")
            for title, link, img in recipes:
                st.markdown(f"- **{title}** - {link}")
                if img != 'No image available':
                    st.image(img, width=200)  # Show recipe image if available
        else:  # If no recipes found
            st.warning(recipes)  # Display the message returned from the backend
    else:
        st.error("Please enter at least one ingredient.")
