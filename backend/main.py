from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Knowledge base with detailed farming info
knowledge = {
    "maize": {
        "keywords": ["maize", "corn", "posho"],
        "answer": "🌽 MAIZE FARMING GUIDE:\n\n1. PLANTING: Plant at start of rainy season (March or September in Uganda). Space seeds 30cm apart, rows 75cm apart.\n\n2. SOIL: Well-drained loam soil with pH 5.5-7.0.\n\n3. FERTILIZER: Apply NPK at planting and top-dress with urea at knee-height.\n\n4. HARVEST: 3-4 months. Harvest when husks turn brown and dry.\n\n5. YIELD: 2-4 tons per acre with good practices."
    },
    "cassava": {
        "keywords": ["cassava", "muwogo"],
        "answer": "🥔 CASSAVA FARMING GUIDE:\n\n1. PLANTING: Use disease-free stem cuttings (25-30cm long). Plant at start of rains.\n\n2. SOIL: Sandy-loam soil. Avoid waterlogged areas.\n\n3. SPACING: 1m x 1m between plants.\n\n4. HARVEST: 8-12 months for early varieties, 12-18 months for late.\n\n5. TIP: Cassava tolerates poor soils and drought better than most crops!"
    },
    "coffee": {
        "keywords": ["coffee", "kaawa"],
        "answer": "☕ COFFEE FARMING GUIDE:\n\n1. VARIETIES: Arabica (high altitude) and Robusta (low altitude). Uganda grows both!\n\n2. LOCATION: Arabica needs 1300-2300m altitude (Mt. Elgon, Rwenzori). Robusta grows at 900-1500m.\n\n3. SHADE: Plant shade trees like bananas or indigenous trees.\n\n4. PRUNING: Prune regularly to maintain 1.5-2m height.\n\n5. HARVEST: Pick only red ripe cherries. Main season October-February."
    },
    "beans": {
        "keywords": ["beans", "bijanjalo", "legumes"],
        "answer": "🫘 BEANS FARMING GUIDE:\n\n1. PLANTING: Plant 2-3 seeds per hole, 5cm deep. Space rows 45cm apart.\n\n2. TIME: Plant at start of rains. Beans grow fast!\n\n3. SOIL: Well-drained, not waterlogged. Add compost if possible.\n\n4. HARVEST: 2-3 months. Harvest when pods turn yellow and dry.\n\n5. TIP: Beans add nitrogen to soil — great for crop rotation!"
    },
    "banana": {
        "keywords": ["banana", "matooke", "gonja"],
        "answer": "🍌 BANANA (MATOOKE) FARMING GUIDE:\n\n1. PLANTING: Use healthy suckers from disease-free plants. Plant 3m apart.\n\n2. SOIL: Rich, well-drained soil with lots of organic matter.\n\n3. WATER: Bananas need consistent moisture. Mulch heavily!\n\n4. CARE: Remove old leaves. Support heavy bunches with poles.\n\n5. HARVEST: 12-18 months. Harvest when fingers are plump and green."
    },
    "groundnuts": {
        "keywords": ["groundnut", "peanut", "gnuts"],
        "answer": "🥜 GROUNDNUTS FARMING GUIDE:\n\n1. PLANTING: Plant 5cm deep, 15cm apart, rows 45cm apart.\n\n2. SOIL: Sandy-loam soil. Loose soil is best for pod development.\n\n3. SEASON: Plant at start of rains.\n\n4. HARVEST: 3-4 months. Pull whole plant when leaves turn yellow.\n\n5. TIP: Groundnuts improve soil fertility by fixing nitrogen!"
    },
    "sweetpotato": {
        "keywords": ["sweet potato", "sweetpotato", "lumonde"],
        "answer": "🍠 SWEET POTATO FARMING GUIDE:\n\n1. PLANTING: Use vine cuttings (25-30cm). Plant on ridges or mounds.\n\n2. SPACING: 30cm between plants, 1m between rows.\n\n3. SOIL: Well-drained sandy-loam. Avoid heavy clay.\n\n4. HARVEST: 3-5 months depending on variety.\n\n5. TIP: Orange-fleshed varieties are rich in Vitamin A — great for nutrition!"
    },
    "tomato": {
        "keywords": ["tomato", "tomatoes", "nyanya"],
        "answer": "🍅 TOMATO FARMING GUIDE:\n\n1. STARTING: Start seeds in a nursery bed. Transplant after 4 weeks.\n\n2. SPACING: 60cm between plants, 90cm between rows.\n\n3. SUPPORT: Stake plants to keep fruits off the ground.\n\n4. WATER: Regular watering. Avoid wetting leaves to prevent disease.\n\n5. HARVEST: 2-3 months after transplanting. Pick when red and firm."
    },
    "onion": {
        "keywords": ["onion", "onions", "kitunguu"],
        "answer": "🧅 ONION FARMING GUIDE:\n\n1. STARTING: Start in nursery. Transplant at 6-8 weeks old.\n\n2. SPACING: 10-15cm between plants, 30cm between rows.\n\n3. WATER: Regular light irrigation. Reduce water when bulbs form.\n\n4. HARVEST: 3-4 months. Harvest when tops fall over and dry.\n\n5. STORAGE: Cure in sun for 3-5 days before storing."
    },
    "pest": {
        "keywords": ["pest", "pests", "insect", "insects", "worm", "aphid"],
        "answer": "🐛 PEST CONTROL TIPS:\n\n1. PREVENTION: Plant resistant varieties. Practice crop rotation.\n\n2. NATURAL: Use neem oil spray. Plant marigolds nearby to repel pests.\n\n3. MONITORING: Check plants weekly for signs of damage.\n\n4. ACTION: Remove infected plants immediately.\n\n5. For specific pest problems, mention your crop and I'll help!"
    },
    "disease": {
        "keywords": ["disease", "diseases", "blight", "wilt", "rot", "fungus"],
        "answer": "🩺 PLANT DISEASE TIPS:\n\n1. PREVENTION: Use clean seeds. Don't overwater. Space plants properly for airflow.\n\n2. EARLY SIGNS: Yellow leaves, spots, wilting, or stunted growth.\n\n3. ACTION: Remove diseased parts. Apply appropriate fungicide if needed.\n\n4. COMMON IN UGANDA: Cassava mosaic, coffee wilt, maize streak virus, banana bacterial wilt.\n\n5. Tell me your crop and symptoms for specific advice!"
    },
    "soil": {
        "keywords": ["soil", "soil type", "fertilizer", "manure", "compost"],
        "answer": "🌍 SOIL HEALTH TIPS:\n\n1. TEST: Check soil by feel — sandy (gritty), clay (sticky), loam (crumbly, best!).\n\n2. IMPROVE: Add compost, animal manure, or mulch.\n\n3. FERTILIZER: NPK for general growth. Urea for leafy crops.\n\n4. PH: Most crops like pH 5.5-7.0. Add lime if too acidic.\n\n5. TIP: Never burn crop residues — they protect and feed the soil!"
    },
    "weather": {
        "keywords": ["weather", "rain", "drought", "dry", "season"],
        "answer": "🌦️ UGANDA WEATHER & FARMING:\n\n1. RAINY SEASONS: March-May (main) and September-November (short).\n\n2. DRY SEASONS: December-February and June-August.\n\n3. PLANTING: Most crops best planted at start of rains.\n\n4. DROUGHT TIP: Mulch heavily. Use drought-tolerant crops like cassava and sorghum.\n\n5. WATER HARVESTING: Collect rainwater from roofs for dry season irrigation."
    }
}

@app.get("/")
def home():
    return {"message": "AgriSense AI is running!"}

@app.get("/chat")
def chat(question: str = ""):
    if question == "":
        return {"answer": "👋 Hello farmer! I'm AgriSense AI. Ask me about any crop or farming topic!\n\nI know about: maize, cassava, coffee, beans, bananas, groundnuts, sweet potatoes, tomatoes, onions, pests, diseases, soil, and weather."}
    
    question_lower = question.lower()
    
    # Search knowledge base
    for crop, info in knowledge.items():
        for keyword in info["keywords"]:
            if keyword in question_lower:
                return {"answer": info["answer"]}
    
    # General fallback
    return {"answer": "🤔 I don't know about that yet. Please ask about:\n\n🌽 Maize\n🥔 Cassava\n☕ Coffee\n🫘 Beans\n🍌 Bananas\n🥜 Groundnuts\n🍠 Sweet Potatoes\n🍅 Tomatoes\n🧅 Onions\n\nOr ask about pests, diseases, soil, or weather!"}
@app.get("/weather")
def get_weather():
    try:
        # Free weather API for Kampala coordinates
        url = "https://api.open-meteo.com/v1/forecast?latitude=0.3476&longitude=32.5825&current_weather=true"
        response = requests.get(url)
        data = response.json()
        
        weather = data["current_weather"]
        return {
            "temperature": f"{weather['temperature']}°C",
            "wind_speed": f"{weather['windspeed']} km/h",
            "condition": weather['weathercode'],
            "location": "Kampala, Uganda"
        }
    except:
        return {"error": "Could not fetch weather data"}

@app.get("/crops")
def list_crops():
    crops = list(knowledge.keys())
    return {"crops": crops}