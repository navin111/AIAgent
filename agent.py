# -*- coding: utf-8 -*-
"""
India Travel AI Agent
Supports: Groq (free), Mistral (free), OpenAI, or Demo mode (no key needed).
"""

import json, random
from typing import Optional

# -----------------------------------------------------------------
# DEMO DATA
# -----------------------------------------------------------------

PLACES = {
    "Rajasthan": [
        {"name": "Jaipur - The Pink City",   "rating": 4.8, "desc": "Amber Fort, Hawa Mahal & vibrant bazaars.",              "cost": "Rs.2,500-6,000/day", "best_time": "Oct-Mar"},
        {"name": "Udaipur - City of Lakes",  "rating": 4.9, "desc": "Lake palaces, royal dining & sunset boat rides.",        "cost": "Rs.3,000-8,000/day", "best_time": "Sep-Mar"},
        {"name": "Jodhpur - The Blue City",  "rating": 4.7, "desc": "Mehrangarh Fort & iconic indigo-painted old city.",      "cost": "Rs.2,000-5,000/day", "best_time": "Oct-Feb"},
        {"name": "Jaisalmer - Golden City",  "rating": 4.6, "desc": "Desert safaris, camel rides & sandstone fort.",          "cost": "Rs.1,500-4,000/day", "best_time": "Nov-Feb"},
    ],
    "Kerala": [
        {"name": "Munnar",                   "rating": 4.8, "desc": "Misty tea plantations & Eravikulam wildlife.",           "cost": "Rs.2,000-5,000/day", "best_time": "Sep-May"},
        {"name": "Alleppey Backwaters",      "rating": 4.9, "desc": "Houseboat stays through lush green canals.",             "cost": "Rs.3,000-9,000/day", "best_time": "Nov-Feb"},
        {"name": "Varkala",                  "rating": 4.6, "desc": "Cliff-top beach, Ayurvedic spas & sunset cafes.",       "cost": "Rs.1,500-4,000/day", "best_time": "Nov-Mar"},
        {"name": "Wayanad",                  "rating": 4.7, "desc": "Tribal culture, waterfalls & jungle trekking.",         "cost": "Rs.2,000-5,500/day", "best_time": "Oct-May"},
    ],
    "Goa": [
        {"name": "North Goa Beaches",        "rating": 4.7, "desc": "Baga, Calangute - nightlife, water sports & shacks.",   "cost": "Rs.2,000-6,000/day", "best_time": "Nov-Feb"},
        {"name": "South Goa",                "rating": 4.8, "desc": "Palolem & Agonda - calm beaches & yoga retreats.",      "cost": "Rs.1,500-5,000/day", "best_time": "Nov-Mar"},
        {"name": "Old Goa Heritage",         "rating": 4.5, "desc": "Portuguese churches & Basilica of Bom Jesus.",          "cost": "Rs.500-2,000/day",   "best_time": "Oct-Feb"},
    ],
    "Himachal Pradesh": [
        {"name": "Manali",                   "rating": 4.8, "desc": "Snow peaks, Rohtang Pass & adventure sports.",          "cost": "Rs.2,000-6,000/day", "best_time": "Oct-Jun"},
        {"name": "Shimla",                   "rating": 4.7, "desc": "Colonial hill station, toy train & Mall Road.",         "cost": "Rs.2,500-7,000/day", "best_time": "Mar-Jun"},
        {"name": "Dharamshala",              "rating": 4.8, "desc": "Tibetan culture, Dalai Lama abode & Himalayan treks.", "cost": "Rs.1,500-4,500/day", "best_time": "Mar-Jun"},
        {"name": "Spiti Valley",             "rating": 4.9, "desc": "Remote high-altitude desert & ancient monasteries.",   "cost": "Rs.1,500-4,000/day", "best_time": "Jun-Sep"},
    ],
    "Uttarakhand": [
        {"name": "Rishikesh",                "rating": 4.8, "desc": "Yoga capital, river rafting & Ganga Aarti.",            "cost": "Rs.1,000-4,000/day", "best_time": "Feb-May"},
        {"name": "Jim Corbett National Park","rating": 4.7, "desc": "India's oldest national park - tiger safaris.",         "cost": "Rs.3,000-9,000/day", "best_time": "Nov-Jun"},
        {"name": "Auli",                     "rating": 4.6, "desc": "Skiing, cable car rides & Himalayan panoramas.",        "cost": "Rs.2,000-6,000/day", "best_time": "Jan-Mar"},
    ],
    "Ladakh": [
        {"name": "Leh & Pangong Lake",       "rating": 4.9, "desc": "High-altitude desert, crystal blue lake & monasteries.","cost": "Rs.2,000-7,000/day", "best_time": "Jun-Sep"},
        {"name": "Nubra Valley",             "rating": 4.8, "desc": "Double-humped camels, sand dunes & Diskit Monastery.", "cost": "Rs.2,500-6,000/day", "best_time": "Jun-Sep"},
    ],
    "Tamil Nadu": [
        {"name": "Mahabalipuram",            "rating": 4.7, "desc": "UNESCO shore temples, rock sculptures & beach.",        "cost": "Rs.1,000-3,500/day", "best_time": "Nov-Mar"},
        {"name": "Ooty",                     "rating": 4.6, "desc": "Nilgiri hills, botanical garden & toy train.",          "cost": "Rs.1,500-4,000/day", "best_time": "Apr-Jun"},
        {"name": "Madurai",                  "rating": 4.8, "desc": "Meenakshi Amman Temple & famous street food.",          "cost": "Rs.1,000-3,000/day", "best_time": "Oct-Mar"},
    ],
    "Karnataka": [
        {"name": "Hampi",                    "rating": 4.9, "desc": "UNESCO Vijayanagara ruins & boulder landscapes.",       "cost": "Rs.1,000-3,500/day", "best_time": "Oct-Feb"},
        {"name": "Coorg (Kodagu)",           "rating": 4.8, "desc": "Coffee estates, waterfalls & misty forest trails.",    "cost": "Rs.2,000-6,000/day", "best_time": "Oct-May"},
        {"name": "Mysuru",                   "rating": 4.7, "desc": "Mysore Palace, Chamundi Hills & Dasara festival.",     "cost": "Rs.1,500-5,000/day", "best_time": "Oct-Mar"},
    ],
}

HOTELS = {
    "budget": [
        {"name": "Zostel Backpackers",   "stars": 2, "price": 900,  "amenities": "Dorms, WiFi, Cafe, Lounge",               "type": "Hostel"},
        {"name": "OYO Comfort Inn",      "stars": 2, "price": 1300, "amenities": "AC, TV, WiFi, 24hr Reception",             "type": "Budget Hotel"},
        {"name": "Treebo Budget Nest",   "stars": 2, "price": 1600, "amenities": "AC, WiFi, Breakfast included",             "type": "Budget Hotel"},
    ],
    "mid": [
        {"name": "FabHotel Premier",     "stars": 3, "price": 2800, "amenities": "Pool, Restaurant, WiFi, Gym",              "type": "Mid-range"},
        {"name": "Lemon Tree Hotel",     "stars": 3, "price": 3500, "amenities": "Restaurant, Bar, Pool, Spa",               "type": "Mid-range"},
        {"name": "The Fern Residency",   "stars": 4, "price": 4200, "amenities": "Rooftop Pool, Multi-cuisine, Spa",         "type": "Superior"},
        {"name": "Radisson Blu",         "stars": 4, "price": 5500, "amenities": "3 Restaurants, Spa, Business Centre",      "type": "Superior"},
    ],
    "luxury": [
        {"name": "Taj Hotels & Resorts", "stars": 5, "price": 9500,  "amenities": "Butler, Fine Dining, Spa, Concierge",     "type": "Luxury"},
        {"name": "Oberoi Grand",         "stars": 5, "price": 12500, "amenities": "Heritage Dining, Private Pool, Luxury Spa","type": "Luxury"},
        {"name": "ITC Grand Chola",      "stars": 5, "price": 8800,  "amenities": "Multi-cuisine, Spa, Pool, Eco-certified", "type": "Luxury"},
        {"name": "The Leela Palace",     "stars": 5, "price": 15000, "amenities": "Royal Suites, Infinity Pool, Helipad",    "type": "Ultra Luxury"},
    ],
}

CITY_STATE = {
    "jaipur":"Rajasthan","udaipur":"Rajasthan","jodhpur":"Rajasthan","jaisalmer":"Rajasthan","rajasthan":"Rajasthan",
    "munnar":"Kerala","alleppey":"Kerala","varkala":"Kerala","wayanad":"Kerala","kochi":"Kerala","kerala":"Kerala",
    "goa":"Goa","baga":"Goa","palolem":"Goa",
    "manali":"Himachal Pradesh","shimla":"Himachal Pradesh","dharamshala":"Himachal Pradesh","spiti":"Himachal Pradesh","himachal":"Himachal Pradesh",
    "rishikesh":"Uttarakhand","corbett":"Uttarakhand","auli":"Uttarakhand","haridwar":"Uttarakhand","uttarakhand":"Uttarakhand",
    "leh":"Ladakh","ladakh":"Ladakh","nubra":"Ladakh","pangong":"Ladakh",
    "ooty":"Tamil Nadu","madurai":"Tamil Nadu","mahabalipuram":"Tamil Nadu","chennai":"Tamil Nadu","tamil":"Tamil Nadu",
    "hampi":"Karnataka","coorg":"Karnataka","mysuru":"Karnataka","mysore":"Karnataka","bangalore":"Karnataka","karnataka":"Karnataka",
}

# -----------------------------------------------------------------
# TOOL FUNCTIONS  (shared by all agent modes)
# -----------------------------------------------------------------

def search_tourist_places(destination: str) -> list:
    d = destination.lower()
    for key, state in CITY_STATE.items():
        if key in d:
            return PLACES.get(state, [])
    for state in PLACES:
        if state.lower() in d:
            return PLACES[state]
    return [
        {"name": "Top Heritage Site - " + destination, "rating": 4.5,
         "desc": "Rich culture and heritage in " + destination + ".",
         "cost": "Rs.1,500-4,000/day", "best_time": "Oct-Mar"},
        {"name": "Nature Escape - " + destination, "rating": 4.3,
         "desc": "Scenic landscapes and wildlife.", "cost": "Rs.2,000-5,000/day", "best_time": "Nov-Feb"},
    ]


def find_hotels(city: str, max_price: int) -> list:
    if max_price <= 2500:
        pool = HOTELS["budget"]
    elif max_price <= 7000:
        pool = HOTELS["budget"] + HOTELS["mid"]
    else:
        pool = HOTELS["mid"] + HOTELS["luxury"]
    locs = ["City Centre", "Heritage Zone", "Business District", "Near Station"]
    results = []
    for h in pool:
        if h["price"] <= max_price:
            hotel = h.copy()
            hotel["address"] = city + " - " + random.choice(locs)
            results.append(hotel)
    return results[:5]


def compare_prices(origin: str, destination: str) -> list:
    return [
        {"mode": "Flight",    "icon": "✈️",  "price": random.randint(3500,13000), "duration": str(random.randint(1,3))+"h "+str(random.randint(5,55))+"m", "provider": "IndiGo / Air India / SpiceJet"},
        {"mode": "Train",     "icon": "🚂",  "price": random.randint(700,3500),   "duration": str(random.randint(6,24))+"h",  "provider": "Indian Railways (IRCTC)"},
        {"mode": "Volvo Bus", "icon": "🚌",  "price": random.randint(400,1500),   "duration": str(random.randint(8,18))+"h",  "provider": "KSRTC / redBus / Volvo"},
        {"mode": "Taxi/Cab",  "icon": "🚗",  "price": random.randint(1800,9000),  "duration": str(random.randint(4,12))+"h",  "provider": "Ola / Uber / Zoomcar"},
    ]

# -----------------------------------------------------------------
# DEMO AGENT  (no key needed)
# -----------------------------------------------------------------

def _detect_state(q: str) -> Optional[str]:
    for key, state in CITY_STATE.items():
        if key in q:
            return state
    return None


def run_demo_agent(user_query: str, trip: dict) -> str:
    q = user_query.lower()
    place_kw = any(w in q for w in ["place","visit","tourist","destination","where","explore","see","attraction","things to do","top"])
    hotel_kw = any(w in q for w in ["hotel","stay","accommodation","room","resort","lodge","hostel"])
    price_kw = any(w in q for w in ["price","cost","flight","train","bus","fare","compare","cheap","how to reach"])
    greet_kw = any(w in q for w in ["hello","hi","namaste","hey","help","what can"])
    state    = _detect_state(q)

    if greet_kw and not (place_kw or hotel_kw or price_kw):
        return (
            "Namaste! I am your India Travel AI Agent.\n\n"
            "What I can do:\n"
            "- Discover top tourist places across India\n"
            "- Compare flight, train & bus prices\n"
            "- Find hotels from budget to luxury\n"
            "- Prepare a booking summary (you pay manually)\n\n"
            "Try: 'Best places in Rajasthan' or 'Hotels in Goa under Rs.5000'\n\n"
            "Tip: Enter a free Groq or Mistral API key in the sidebar for full AI mode."
        )

    if place_kw and state:
        places = search_tourist_places(state)
        lines  = ["Top Places to Visit in " + state + "\n"]
        for i, p in enumerate(places, 1):
            lines.append(str(i) + ". " + p["name"] + "  (" + str(p["rating"]) + "/5)")
            lines.append("   " + p["desc"])
            lines.append("   Cost: " + p["cost"] + "  |  Best time: " + p["best_time"] + "\n")
        lines.append("Use the Places tab on the right for a visual card view.")
        return "\n".join(lines)

    if place_kw and not state:
        return (
            "Popular India Destinations\n\n"
            "North: Rajasthan, Himachal Pradesh, Uttarakhand, Ladakh\n"
            "South: Kerala, Goa, Karnataka, Tamil Nadu\n"
            "East:  Darjeeling, Sikkim, Odisha\n\n"
            "Top picks for first-timers:\n"
            "1. Rajasthan - Palaces, forts and desert magic\n"
            "2. Kerala    - Backwaters, tea hills, tropical beaches\n"
            "3. Goa       - Sun, sand and Portuguese heritage\n\n"
            "Which state interests you? Ask me to dig deeper!"
        )

    if hotel_kw:
        budget = trip.get("budget", "Mid-range")
        mxp    = 8000 if "Luxury" in budget else (4000 if "Mid" in budget else 2000)
        city   = state if state else "Jaipur"
        hotels = find_hotels(city, mxp)
        lines  = ["Hotels in " + city + "\n"]
        for h in hotels[:4]:
            lines.append(h["name"] + "  " + ("★" * h["stars"]))
            lines.append("   " + h["amenities"])
            lines.append("   Rs." + str(h["price"]) + "/night  |  " + h["address"] + "\n")
        lines.append("Go to the Hotels tab to select and create your booking summary.")
        return "\n".join(lines)

    if price_kw:
        origin, dest = "Delhi", state if state else "destination"
        for marker in ["to", "from"]:
            if marker in q:
                parts = q.split(marker)
                if len(parts) == 2:
                    origin = parts[0].strip().title()
                    dest   = parts[1].strip().title()
                    break
        options  = compare_prices(origin, dest)
        cheapest = min(options, key=lambda x: x["price"])
        lines    = ["Price Comparison: " + origin + " to " + dest + "\n"]
        for o in options:
            tag = "  <-- Best Value" if o == cheapest else ""
            lines.append(o["icon"] + " " + o["mode"] + tag)
            lines.append("   Rs." + str(o["price"]) + "  |  " + o["duration"] + "  |  " + o["provider"] + "\n")
        lines.append("Use the Prices tab for a live comparison.")
        return "\n".join(lines)

    return (
        "I can help you plan an amazing India trip! Try:\n"
        "- 'Best places in Kerala in December'\n"
        "- 'Find luxury hotels in Udaipur'\n"
        "- 'Compare flight vs train from Mumbai to Goa'\n\n"
        "Or use the tabs on the right to explore directly."
    )

# -----------------------------------------------------------------
# LLM BUILDER  -  picks the right LangChain LLM from provider+key
# -----------------------------------------------------------------

def _build_llm(provider: str, api_key: str):
    """Return a LangChain chat model for the chosen provider."""
    if provider == "groq":
        from langchain_groq import ChatGroq
        # llama-3.3-70b-versatile supports tool-calling on Groq free tier
        return ChatGroq(model="llama-3.3-70b-versatile", temperature=0.4, groq_api_key=api_key)

    elif provider == "mistral":
        from langchain_mistralai import ChatMistralAI
        # mistral-small-latest is free-tier on Mistral La Plateforme
        return ChatMistralAI(model="mistral-small-latest", temperature=0.4, mistral_api_key=api_key)

    else:  # openai
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(model="gpt-4o-mini", temperature=0.4, openai_api_key=api_key)

# -----------------------------------------------------------------
# LANGCHAIN AGENT  (Groq / Mistral / OpenAI)
# -----------------------------------------------------------------

def run_langchain_agent(user_query: str, provider: str, api_key: str, trip: dict) -> str:
    try:
        from langchain.agents import AgentExecutor, create_tool_calling_agent
        from langchain_core.tools import tool
        from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

        @tool
        def tool_search_places(destination: str) -> str:
            """Search top tourist places in an Indian destination or state."""
            return json.dumps(search_tourist_places(destination), ensure_ascii=False)

        @tool
        def tool_find_hotels(query: str) -> str:
            """Find hotels. Input format: 'city, max_price_in_rupees'  e.g. 'Jaipur, 5000'"""
            parts = query.split(",")
            city  = parts[0].strip()
            try:    mxp = int(parts[1].strip())
            except: mxp = 5000
            return json.dumps(find_hotels(city, mxp), ensure_ascii=False)

        @tool
        def tool_compare_prices(route: str) -> str:
            """Compare travel prices. Input format: 'origin to destination'  e.g. 'Delhi to Jaipur'"""
            parts  = route.split(" to ")
            origin = parts[0].strip() if len(parts) > 1 else "Delhi"
            dest   = parts[1].strip() if len(parts) > 1 else route
            return json.dumps(compare_prices(origin, dest), ensure_ascii=False)

        llm   = _build_llm(provider, api_key)
        tools = [tool_search_places, tool_find_hotels, tool_compare_prices]

        system = (
            "You are an expert India Travel Agent AI. Help users with:\n"
            "1. Top tourist places in any Indian state or city\n"
            "2. Comparing flight / train / bus / cab prices\n"
            "3. Finding hotels within a given budget\n"
            "Payment is always done manually by the user - never request payment details.\n"
            "Prices are in Indian Rupees (Rs.). Be warm, concise, use emojis.\n"
            "Current trip context: " + json.dumps(trip)
        )

        prompt = ChatPromptTemplate.from_messages([
            ("system", system),
            ("human", "{input}"),
            MessagesPlaceholder("agent_scratchpad"),
        ])

        agent    = create_tool_calling_agent(llm, tools, prompt)
        executor = AgentExecutor(agent=agent, tools=tools, verbose=False, max_iterations=4, handle_parsing_errors=True)
        result   = executor.invoke({"input": user_query})
        return result.get("output", "Sorry, I could not process that. Please try again.")

    except Exception as e:
        err = str(e)[:200]
        return (
            "AI agent error (" + provider + "): " + err + "\n\n"
            "Falling back to demo mode...\n\n" + run_demo_agent(user_query, trip)
        )

# -----------------------------------------------------------------
# PUBLIC ENTRY POINT
# -----------------------------------------------------------------

def detect_provider(api_key: str) -> Optional[str]:
    """Guess the provider from the key prefix."""
    if not api_key:
        return None
    k = api_key.strip()
    if k.startswith("gsk_"):
        return "groq"
    if k.startswith("sk-") and len(k) > 50:
        return "openai"
    if len(k) >= 32:          # Mistral keys are 32-char hex strings
        return "mistral"
    return None


def run_agent(user_query: str, provider: Optional[str], api_key: Optional[str], trip: dict) -> str:
    if provider and api_key:
        return run_langchain_agent(user_query, provider, api_key.strip(), trip)
    return run_demo_agent(user_query, trip)