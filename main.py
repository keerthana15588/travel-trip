# import streamlit as st
# from agent import get_place_summary, generate_itinerary
# from dotenv import load_dotenv
# load_dotenv()

# st.set_page_config(page_title="AI Travel Tip Agent", layout="wide", page_icon="🧳")

# st.markdown(
#     """
#     <style>
#         body {
#             background-color: #f0f8ff;
#         }
#         .big-title {
#             font-size: 36px;
#             color: #2e8b57;
#             font-weight: bold;
#         }
#         .card {
#             background-color: #fff8dc;
#             padding: 20px;
#             border-radius: 12px;
#             box-shadow: 2px 2px 12px #aaa;
#         }
#     </style>
#     """,
#     unsafe_allow_html=True
# )

# st.markdown('<div class="big-title">🌍 Travel Trip Planner using Agentic AI</div>', unsafe_allow_html=True)

# col1, col2 = st.columns([1, 1])
# with col1:
#     place = st.text_input("Enter a Destination (e.g., Paris, Goa, Tokyo)")
# with col2:
#     budget = st.number_input("Your Budget (INR)", value=5000, step=500)

# if st.button("Plan My Trip ✈️"):
#     with st.spinner("Generating trip..."):
#         summary = get_place_summary(place)
#         plan = generate_itinerary(place, budget)

#         st.markdown("### 📍 Destination Summary")
#         st.markdown(f"<div class='card'>{summary}</div>", unsafe_allow_html=True)

#         st.markdown("### 🗓️ Itinerary Plan")
#         st.markdown(f"<div class='card'>{plan}</div>", unsafe_allow_html=True)

# st.markdown("---")
# st.markdown("💡 Made with OpenAI, Tavily, Streamlit", unsafe_allow_html=True)
import streamlit as st
from agent import get_travel_tips, generate_itinerary
from io import StringIO

st.set_page_config(page_title="WanderWise", layout="centered")

# 🎨 Background
st.image("assets/background.jpg", use_container_width=True)


st.title("🌍 WanderWise – AI Travel Tip Agent")

# 🧭 Input section
place = st.text_input("📍 Where are you going?")
budget = st.number_input("💰 Budget (₹)", min_value=1000, step=500)
days = st.slider("📅 Number of Days", 1, 10, 3)

if st.button("✈️ Plan My Trip"):
    with st.spinner("Crafting your adventure..."):
        tips = get_travel_tips(place)
        itinerary = generate_itinerary(place, budget, days)

        # 💬 Travel Tips
        st.subheader("🎒 Travel Tips")
        st.success(tips)

        # 📅 Itinerary (Expandable by day)
        st.subheader("🗓️ Day-wise Itinerary")
        for i, section in enumerate(itinerary.split("Day")[1:], start=1):
            st.expander(f"📆 Day {i}").write("Day" + section)

        # 🌍 Google Map Embed
        map_url = f"https://www.google.com/maps/place/{place.replace(' ', '+')}"
        st.markdown(f"[🗺️ View {place} on Google Maps]({map_url})", unsafe_allow_html=True)

        # 📷 Unsplash image (static/fallback image)
        st.image(f"https://source.unsplash.com/featured/?{place}", caption=f"{place} view")

        # 📩 Download Plan
        st.download_button("📥 Download Plan", itinerary, file_name="travel_plan.txt")

