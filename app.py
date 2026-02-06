import streamlit as st
from google import genai
from PIL import Image
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def get_gemini_response(prompt, image):
    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=[prompt, image],
    )
    return response.text

st.set_page_config(page_title="Calories Advisor App")

st.title("🍽️ Calories Advisor App")

uploaded_file = st.file_uploader("Upload food image", type=["jpg", "jpeg", "png"])

image = None

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_container_width=True)

submit = st.button("Tell me about calories")

prompt = """
You are a professional nutritionist.

From the given image:

1. Identify each food item
2. Estimate calories per item
3. Calculate total calories

Format:
1. Item – calories

Then:
- Say if meal is healthy
- Give % split of carbs, protein, fats, fiber, sugar

Keep concise.
"""

if submit:
    if image is None:
        st.warning("Please upload an image first.")
    else:
        with st.spinner("Analyzing..."):
            result = get_gemini_response(prompt, image)

        st.subheader("🥗 Nutrition Analysis")
        st.write(result)

