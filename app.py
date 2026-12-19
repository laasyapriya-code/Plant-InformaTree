import streamlit as st
from PIL import Image
from datetime import date

from disease_detection import predict_disease
from care_module import get_disease_info
from recommendation_module import recommend_plants
from plant_database import get_plant_info
from plant_detection import identify_plant

from watering_module import (
    record_watering,
    get_all_watering_reminders,
    update_watering_record
)


# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="Plant InformaTree",
    page_icon="🌱",
    layout="wide"
)


# -----------------------------------
# HELPER FUNCTION
# -----------------------------------

def display_information(title, information):

    st.markdown(f"### {title}")

    if not information:
        st.write("Information is currently unavailable.")
        return

    if isinstance(information, str):
        st.write(information)

    elif isinstance(information, dict):
        for key, value in information.items():
            st.write(f"**{key.replace('_', ' ').title()}:**")
            st.write(value)

    elif isinstance(information, (list, tuple)):
        for item in information:
            if isinstance(item, dict):
                st.write(
                    "**" + item.get(
                        "question",
                        item.get("title", "Information")
                    ) + "**"
                )
                st.write(
                    item.get("answer", item.get("description", str(item)))
                )
            else:
                st.markdown(f"- {item}")

    else:
        st.write(information)


# -----------------------------------
# APPLICATION HEADER
# -----------------------------------

st.title("🌱 Plant InformaTree")

st.subheader("Your AI-powered Plant Companion")

st.write(
    "Discover plants, explore plant health, "
    "and learn how to care for your green friends."
)

st.divider()


# -----------------------------------
# SIDEBAR NAVIGATION
# -----------------------------------

st.sidebar.title("🌿 Plant InformaTree")

page = st.sidebar.radio(
    "Choose a feature",
    [
        "Home",
        "Plant Identification",
        "Disease Detection",
        "Plant Recommendations",
        "Plant Care Guide",
        "Watering Reminders"
    ]
)


# -----------------------------------
# HOME PAGE
# -----------------------------------

if page == "Home":

    st.header("Welcome to Plant InformaTree! 🌿")

    st.write(
        "Your journey towards healthier plants starts here."
    )

    st.info(
        "Identify plants, explore possible diseases, "
        "find suitable plants, and learn how to care for them."
    )

    st.subheader("What can you do here?")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 🌱 Plant Identification")

        st.write(
            "Upload a plant image and explore its identity."
        )

        st.markdown("### 🩺 Disease Detection")

        st.write(
            "Explore possible plant diseases and their remedies."
        )

    with col2:

        st.markdown("### 🌿 Plant Recommendations")

        st.write(
            "Find plants based on your budget and environment."
        )

        st.markdown("### 💧 Plant Care Guide")

        st.write(
            "Learn about watering, sunlight, and soil requirements."
        )


# -----------------------------------
# PLANT IDENTIFICATION
# -----------------------------------

elif page == "Plant Identification":

    st.header("🌱 Plant Identification")

    st.write(
        "Upload a photograph of a plant or leaf "
        "to explore its possible identity."
    )

    st.info(
        "This experimental feature uses our trained "
        "MobileNetV2 model to compare the uploaded image "
        "with the 38 classes represented in the PlantVillage dataset."
    )

    st.warning(
        "This model was trained for PlantVillage crop and disease "
        "classification, not general identification of every plant "
        "species. It may produce incorrect predictions, including "
        "high-confidence predictions for unsupported plants."
    )

    st.divider()

    uploaded_image = st.file_uploader(
        "Upload your plant photograph",
        type=["jpg", "jpeg", "png"],
        key="plant_image"
    )

    if uploaded_image is not None:

        try:

            image = Image.open(uploaded_image).convert("RGB")

            st.image(
                image,
                caption="Your uploaded plant",
                use_container_width=True
            )

            if st.button("Analyse Image", type="primary"):

                with st.spinner("Analysing your plant image..."):

                    results = identify_plant(image)

                if results:

                    best_prediction = results[0]

                    st.divider()

                    st.subheader("🔍 Experimental Model Output")

                    st.write("**Closest matching PlantVillage class:**")

                    readable_label = (
                        best_prediction["label"]
                        .replace("___", " - ")
                        .replace("_", " ")
                    )

                    st.write(readable_label)

                    confidence = (
                        best_prediction["confidence"] * 100
                    )

                    st.metric(
                        "Model Confidence",
                        f"{confidence:.2f}%"
                    )

                    st.subheader("Top 3 Model Predictions")

                    for result in results:

                        label = (
                            result["label"]
                            .replace("___", " - ")
                            .replace("_", " ")
                        )

                        score = result["confidence"]

                        st.write(
                            f"**{label}** — {score * 100:.2f}%"
                        )

                        st.progress(
                            min(max(score, 0.0), 1.0)
                        )

                    st.warning(
                        "These are model predictions, not confirmed "
                        "plant identifications. The model always selects "
                        "from its 38 trained classes. Confidence does "
                        "not guarantee correctness."
                    )

                    st.info(
                        "For reliable identification, compare the "
                        "prediction with the actual plant's features "
                        "and seek expert confirmation when necessary."
                    )

                else:

                    st.error(
                        "No plant predictions could be generated."
                    )

        except Exception as e:

            st.error(
                "Unable to process this image. "
                "Please check the uploaded photograph "
                "and model files."
            )

            st.exception(e)


# -----------------------------------
# DISEASE DETECTION
# -----------------------------------

elif page == "Disease Detection":

    st.header("🩺 Plant Disease Detection")

    st.write(
        "Upload a photograph of a plant leaf "
        "to explore its health and receive care information."
    )

    st.info(
        "Our MobileNetV2 model was trained using the "
        "PlantVillage dataset containing 38 classes."
    )

    st.warning(
        "Predictions may be unreliable for unsupported plants "
        "or photographs taken in different conditions. "
        "Model confidence is not a guarantee of accuracy."
    )

    uploaded_leaf = st.file_uploader(
        "Upload a leaf photograph",
        type=["jpg", "jpeg", "png"],
        key="disease_image"
    )

    if uploaded_leaf is not None:

        try:

            leaf_image = Image.open(uploaded_leaf).convert("RGB")

            st.image(
                leaf_image,
                caption="Uploaded leaf photograph",
                use_container_width=True
            )

            if st.button("Analyze Plant Health", type="primary"):

                with st.spinner("Analyzing your plant..."):

                    results = predict_disease(leaf_image)

                if not results:

                    st.error("No predictions were generated.")

                else:

                    best_prediction = results[0]

                    predicted_label = best_prediction["label"]

                    confidence = (
                        best_prediction["confidence"] * 100
                    )

                    parts = predicted_label.split("___", 1)

                    plant_name = parts[0].replace("_", " ")

                    condition_name = (
                        parts[1].replace("_", " ")
                        if len(parts) > 1
                        else "Unknown"
                    )

                    st.divider()

                    st.subheader("🌿 AI Analysis Results")

                    col1, col2 = st.columns(2)

                    with col1:

                        st.metric(
                            "Predicted Plant",
                            plant_name
                        )

                    with col2:

                        st.metric(
                            "Model Confidence",
                            f"{confidence:.2f}%"
                        )

                    st.write(
                        f"**Predicted condition:** {condition_name}"
                    )

                    if condition_name.lower() == "healthy":

                        st.success(
                            "The model classified this leaf as healthy."
                        )

                    else:

                        st.warning(
                            f"Possible condition detected: {condition_name}"
                        )

                    st.subheader("Top 3 Predictions")

                    for result in results:

                        label = result["label"].replace(
                            "___", " - "
                        )

                        score = result["confidence"]

                        st.write(
                            f"**{label}** — {score * 100:.2f}%"
                        )

                        st.progress(
                            min(max(score, 0.0), 1.0)
                        )

                    st.divider()

                    st.subheader("🌱 Plant Care Information")

                    with st.spinner(
                        "Loading plant care information..."
                    ):

                        care_info = get_disease_info(predicted_label)

                    if care_info is None:

                        st.warning(
                            "The disease prediction was successful, "
                            "but detailed care information could not "
                            "be found for this exact prediction."
                        )

                        st.write("Model label:", predicted_label)

                    elif care_info.get("status") == "healthy":

                        st.success(
                            care_info.get(
                                "message",
                                "The model classified this plant as healthy."
                            )
                        )

                        st.write(care_info.get("note", ""))

                    else:

                        st.write(
                            "**Condition:**",
                            care_info.get(
                                "disease_name",
                                condition_name
                            )
                        )

                        if care_info.get("scientific_cause"):

                            st.write(
                                "**Scientific cause:**",
                                care_info["scientific_cause"]
                            )

                        display_information(
                            "🔍 Symptoms",
                            care_info.get("symptoms")
                        )

                        display_information(
                            "🦠 Causes",
                            care_info.get("causes")
                        )

                        display_information(
                            "🩹 Suggested Remedies",
                            care_info.get("remedies")
                        )

                        display_information(
                            "🛡️ Prevention",
                            care_info.get("prevention")
                        )

                        faqs = care_info.get("faqs")

                        if faqs:

                            st.markdown(
                                "### ❓ Frequently Asked Questions"
                            )

                            if isinstance(faqs, dict):

                                for question, answer in faqs.items():

                                    with st.expander(str(question)):
                                        st.write(answer)

                            elif isinstance(faqs, (list, tuple)):

                                for index, faq in enumerate(faqs):

                                    if isinstance(faq, dict):

                                        question = faq.get(
                                            "question",
                                            f"Question {index + 1}"
                                        )

                                        answer = faq.get(
                                            "answer",
                                            "No answer available."
                                        )

                                    else:

                                        question = f"Question {index + 1}"
                                        answer = faq

                                    with st.expander(str(question)):
                                        st.write(answer)

                            else:

                                st.write(faqs)

                    if care_info and care_info.get("diagnosis_notice"):

                        st.info(care_info["diagnosis_notice"])

                    st.caption(
                        "AI predictions are screening results, "
                        "not confirmed diagnoses. Consult an "
                        "agricultural expert before applying treatments."
                    )

        except Exception as e:

            st.error(
                "Unable to analyze this image. "
                "Please check the image and model files."
            )

            st.exception(e)


# -----------------------------------
# PLANT RECOMMENDATIONS
# -----------------------------------

elif page == "Plant Recommendations":

    st.header("🌿 Find Your Perfect Plant")

    st.write(
        "Tell us about your environment "
        "to explore suitable plants."
    )

    st.divider()

    st.subheader("Your Preferences")

    budget = st.number_input(
        "Your plant budget (₹)",
        min_value=0,
        max_value=100000,
        value=500,
        step=50
    )

    location = st.text_input(
        "Enter your city or location"
    )

    housing = st.selectbox(
        "Where do you want to grow your plant?",
        [
            "Indoor",
            "Apartment",
            "Balcony",
            "Terrace garden",
            "Independent house",
            "Outdoor",
            "Garden"
        ]
    )

    sunlight = st.selectbox(
        "How much sunlight is available?",
        ["Low", "Medium", "High"]
    )

    maintenance = st.selectbox(
        "Preferred maintenance level",
        ["Low", "Medium", "High"]
    )

    soil = st.selectbox(
        "What type of soil do you have?",
        [
            "Well-draining",
            "Sandy",
            "Loamy",
            "Fertile",
            "Moist",
            "Cactus"
        ]
    )

    if st.button("Find Suitable Plants", type="primary"):

        preferences = {
            "budget": budget,
            "location": location,
            "housing": housing,
            "sunlight": sunlight,
            "maintenance": maintenance,
            "soil": soil
        }

        with st.spinner("Finding suitable plants..."):

            recommendations = recommend_plants(preferences)

        st.divider()

        if recommendations:

            st.success(
                f"Found {len(recommendations)} suitable plant(s)!"
            )

            for index, plant in enumerate(recommendations, start=1):

                with st.expander(
                    f"{index}. {plant['plant_name']} "
                    f"({plant['price_range']})",
                    expanded=(index == 1)
                ):

                    st.write(
                        "**Scientific name:**",
                        plant["scientific_name"]
                    )

                    st.write(
                        "**Estimated price:**",
                        plant["price_range"]
                    )

                    st.write(
                        "**Watering:**",
                        plant["watering"]
                    )

                    st.write(
                        "**Sunlight:**",
                        plant["sunlight"]
                    )

                    st.write(
                        "**Soil:**",
                        plant["soil"]
                    )

                    st.write(
                        "**Maintenance:**",
                        plant["maintenance"]
                    )

                    st.write(
                        "**Suitable environment:**",
                        ", ".join(plant["environment"])
                    )

                    st.write(
                        "**Why this plant was recommended:**"
                    )

                    for reason in plant["reasons"]:

                        st.markdown(f"- {reason}")

                    st.caption(plant["description"])

            st.info(
                "Plant prices are approximate and may vary "
                "between nurseries. Check actual soil and "
                "weather conditions before choosing a plant."
            )

        else:

            st.warning(
                "No plants matched all your main preferences. "
                "Try increasing your budget or changing your "
                "housing, sunlight, or maintenance preferences."
            )


# -----------------------------------
# PLANT CARE GUIDE
# -----------------------------------

elif page == "Plant Care Guide":

    st.header("💧 Plant Care Guide")

    st.write(
        "Learn the basic requirements for keeping plants healthy."
    )

    plant_name = st.text_input(
        "Enter a plant name"
    )

    if st.button("Explore Care Information"):

        if plant_name.strip():

            plant_info = get_plant_info(plant_name)

            if plant_info:

                st.subheader(plant_info["plant_name"])

                st.write(
                    "**Scientific name:**",
                    plant_info["scientific_name"]
                )

                st.write(
                    "**Watering:**",
                    plant_info["watering"]
                )

                st.write(
                    "**Sunlight:**",
                    plant_info["sunlight"]
                )

                st.write(
                    "**Soil:**",
                    plant_info["soil"]
                )

                st.write(
                    "**Maintenance:**",
                    plant_info["maintenance"]
                )

                st.write(
                    "**Suitable environment:**",
                    ", ".join(plant_info["environment"])
                )

                st.write(
                    "**Approximate price:**",
                    plant_info["price_range"]
                )

                st.info(plant_info["description"])

            else:

                st.warning(
                    "Plant information is not available "
                    "in our database yet."
                )

        else:

            st.warning("Please enter a plant name.")


# -----------------------------------
# WATERING REMINDERS
# -----------------------------------

elif page == "Watering Reminders":

    st.header("💧 Plant Watering Reminders")

    st.write(
        "Track when you last watered your plants "
        "and calculate your next soil-check reminder."
    )

    st.info(
        "Your reminders are stored using SQLite. "
        "Always check soil moisture before watering."
    )

    st.divider()

    st.subheader("Add a Watering Record")

    with st.form("watering_form"):

        plant_name = st.text_input(
            "Plant name",
            placeholder="Example: Money Plant"
        )

        nickname = st.text_input(
            "Plant nickname (optional)",
            placeholder="Example: My balcony plant"
        )

        watered_date = st.date_input(
            "Last watered date",
            value=date.today(),
            max_value=date.today()
        )

        interval_days = st.number_input(
            "Days between soil-check reminders",
            min_value=1,
            max_value=60,
            value=7
        )

        notes = st.text_area(
            "Notes (optional)",
            placeholder="Example: Watered after checking dry soil."
        )

        submitted = st.form_submit_button(
            "Save Watering Reminder",
            type="primary"
        )

    if submitted:

        if not plant_name.strip():

            st.warning("Please enter a plant name.")

        else:

            try:

                record = record_watering(
                    plant_name=plant_name.strip(),
                    watered_date=watered_date,
                    interval_days=int(interval_days),
                    nickname=nickname.strip() or None,
                    notes=notes
                )

                st.success(
                    f"Watering record saved for {record['plant_name']}!"
                )

                st.metric(
                    "Next soil-check date",
                    record["next_check_date"]
                )

                st.info(record["reminder_note"])

            except Exception as e:

                st.error(f"Could not save the reminder: {e}")

    st.divider()

    st.subheader("🌱 Your Saved Watering Reminders")

    try:

        reminders = get_all_watering_reminders()

        if reminders:

            for reminder in reminders:

                display_name = reminder["plant_name"]

                if reminder["nickname"]:
                    display_name += f" ({reminder['nickname']})"

                with st.expander(
                    f"🌿 {display_name} — {reminder['status']}"
                ):

                    st.write(
                        "**Last watered:**",
                        reminder["last_watered"]
                    )

                    st.write(
                        "**Next soil check:**",
                        reminder["next_check_date"]
                    )

                    st.write(
                        "**Reminder interval:**",
                        f"{reminder['interval_days']} days"
                    )

                    st.write(
                        "**Notes:**",
                        reminder["notes"] or "No notes added."
                    )

                    st.info(reminder["reminder_note"])

                    if reminder["days_remaining"] < 0:

                        st.warning(
                            "This soil check is overdue. "
                            "Check the soil moisture."
                        )

                    elif reminder["days_remaining"] == 0:

                        st.warning(
                            "Check the soil moisture today."
                        )

                    else:

                        st.success(
                            f"Next soil check in "
                            f"{reminder['days_remaining']} day(s)."
                        )

                    if st.button(
                        "Mark as Watered Today",
                        key=f"watered_{reminder['id']}"
                    ):

                        updated = update_watering_record(
                            record_id=reminder["id"],
                            last_watered=date.today(),
                            notes="Watering record updated today."
                        )

                        if updated:

                            st.success(
                                "Watering record updated successfully!"
                            )

                            st.rerun()

                        else:

                            st.error("Could not update this record.")

        else:

            st.info(
                "No watering records yet. "
                "Add your first plant above!"
            )

    except Exception as e:

        st.error(
            f"Unable to load watering reminders: {e}"
        )


# -----------------------------------
# FOOTER
# -----------------------------------

st.divider()

st.caption(
    "Plant InformaTree | Growing knowledge, one plant at a time 🌱"
)
