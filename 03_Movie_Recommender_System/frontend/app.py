
import streamlit as st
import requests


# Page configuration
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="centered"
)


# FastAPI backend URL
API_URL = "http://127.0.0.1:8000"


# Application title
st.title("🎬 Movie Recommendation System")

st.write(
    "Discover movies similar to your favourite movies!"
)

st.divider()


# User input
movie_name = st.text_input(
    "Enter your favourite movie name:",
    placeholder="Example: Avatar"
)


# Number of recommendations
number_of_movies = st.slider(
    "Number of recommendations",
    min_value=1,
    max_value=30,
    value=10
)


# Recommendation button
if st.button("Recommend Movies", type="primary"):

    if not movie_name.strip():

        st.warning("Please enter a movie name.")

    else:

        try:

            with st.spinner("Finding similar movies..."):

                response = requests.get(
                    f"{API_URL}/recommend/{requests.utils.quote(movie_name.strip(), safe='')}",
                    params={"n": number_of_movies},
                    timeout=60
                )

            if response.status_code == 200:

                data = response.json()

                st.success(
                    f"Recommendations for: {data['matched_movie']}"
                )

                st.subheader("🍿 Movies Suggested For You")

                for i, movie in enumerate(
                    data["recommendations"], start=1
                ):

                    st.write(
                        f"**{i}. {movie['title']}**"
                    )

                    st.caption(
                        f"Similarity Score: "
                        f"{movie['similarity_score']}"
                    )

                    st.divider()

            else:

                try:
                    error_message = response.json().get(
                        "detail", "Something went wrong."
                    )
                except ValueError:
                    error_message = response.text

                st.error(error_message)

        except requests.exceptions.ConnectionError:

            st.error(
                "Cannot connect to FastAPI. "
                "Please start your backend first."
            )

        except requests.exceptions.Timeout:

            st.error(
                "The API request timed out. Please try again."
            )

        except requests.exceptions.RequestException as error:

            st.error(f"Request failed: {error}")


# Footer
st.divider()

st.caption(
    "Built with Python, FastAPI, Streamlit, TF-IDF and Cosine Similarity."
)
# any feature can be added . 