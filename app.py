import streamlit as st
from google import genai

# Use your AI Studio API key
client = genai.Client(api_key="API_KEY", http_options={"api_version": "v1"})

def generate_itinerary(destination, days, nights, interests):

    prompt = f"""
    Create a detailed travel itinerary.

    Destination: {destination}
    Days: {days}
    Nights: {nights}
    Interests: {interests}

    Include:
    - Day-wise breakdown
    - Attractions
    - Dining recommendations
    - Travel tips
    """

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt
    )


    return response.text


def main():
    st.title("Travel Itinerary Generator")

    destination = st.text_input("Destination")
    days = st.number_input("Days", min_value=1)
    nights = st.number_input("Nights", min_value=0)
    interests = st.text_area("Interests")

    if st.button("Generate Itinerary"):
        if destination:
            itinerary = generate_itinerary(destination, days, nights, interests)
            st.text_area("Generated Itinerary", itinerary, height=400)
        else:
            st.error("Please enter destination.")


if __name__ == "__main__":
    main()