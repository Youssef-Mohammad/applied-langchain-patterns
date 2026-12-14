import streamlit as st
import langchain_helper as helper

st.set_page_config(
    page_title="Pet Name Generator",
    page_icon="🐾",
    layout="centered",
)

st.title("🐾 Pet Name Generator")
st.caption("Enter any pet type and color in the sidebar to generate tailored name ideas.")
st.divider()

with st.sidebar:
    st.header("Pet Details")
    animal_type = st.text_input(
        "Type of pet",
        value="cat",
        max_chars=30,
        placeholder="e.g., cat, dog, bearded dragon, rabbit",
    )
    color = st.text_input(
        f"Color of your {animal_type.strip() or 'pet'}",
        value="white",
        max_chars=20,
        placeholder="e.g., white, tabby, golden",
    )
    generate_clicked = st.button("Generate Names", type="primary", use_container_width=True)

if generate_clicked:
    clean_animal = animal_type.strip()
    clean_color = color.strip()

    if not clean_animal or not clean_color:
        st.warning("Please enter both a pet type and a color before generating names.")
    else:
        with st.spinner(f"Generating names for a {clean_color} {clean_animal}..."):
            names = helper.generate_pet_names(clean_animal, clean_color)

        st.toast("Names generated!", icon="✨")
        st.subheader(f"Suggested Names for Your {clean_color.title()} {clean_animal.title()}")
        st.markdown(names)