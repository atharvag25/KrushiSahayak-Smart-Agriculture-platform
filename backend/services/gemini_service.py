import os
import json
from groq import Groq
from services.crop_profiles import get_crop_profile

_client = None

def _get_client():
    """Lazily initialize Groq client so dotenv is loaded first."""
    global _client
    if _client is None:
        api_key = os.getenv("GROQ_API_KEY", "")
        if api_key:
            _client = Groq(api_key=api_key)
    return _client


def _call_groq(messages: list, max_tokens: int = 2048, temperature: float = 0.7) -> str:
    """Make a Groq API call. Returns response text or raises."""
    client = _get_client()
    if not client:
        raise RuntimeError("Groq client not initialized — check GROQ_API_KEY in .env")

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        max_tokens=max_tokens,
        temperature=temperature,
    )
    return response.choices[0].message.content.strip()


# ── Crop Validation for ANY Location ─────────────────────────────────────────

def validate_crops_for_location(ml_crops: list, location: str, soil: dict, weather: dict) -> dict:
    """
    Use Groq to validate and correct ML crop predictions based on actual
    geographic and agronomic knowledge of ANY location worldwide.
    Works for Jammu & Kashmir (apple), Kerala (coconut/rubber), Punjab (wheat),
    Maharashtra districts, or any other region.
    """
    client = _get_client()
    if not client or not location:
        return {"validated_crops": ml_crops, "corrections_made": False,
                "location_notes": "", "removed_crops": [], "added_crops": []}

    prompt = f"""You are a world-class agronomist with expert knowledge of crops grown in every region of India and the world.

A machine learning model predicted these crops based only on soil chemistry:
ML Predictions: {ml_crops}

Farmer's location: {location}
Soil data: N={soil.get('N')}, P={soil.get('P')}, K={soil.get('K')}, pH={soil.get('pH')}
Current weather: Temperature={weather.get('temperature')}°C, Rainfall={weather.get('rainfall')}mm/hr, Humidity={weather.get('humidity')}%

Your task — use your geographic and agronomic knowledge:
1. Identify what region/state/country "{location}" is in
2. Determine what crops are ACTUALLY and TRADITIONALLY grown in {location}
3. Check if the ML predictions match real crops grown there
4. Remove crops that are NOT grown in {location} (e.g. mango is not grown in Kashmir)
5. Add crops that ARE grown in {location} and match the soil/weather (e.g. apple for Kashmir, coconut for Kerala, wheat for Punjab, cotton for Vidarbha)
6. Return exactly 3 best crops for this location

Examples:
- Jammu & Kashmir → Apple, Saffron, Walnut, Cherry, Pear
- Kerala → Coconut, Rubber, Rice, Banana, Pepper, Cardamom
- Punjab → Wheat, Rice, Maize, Cotton, Sugarcane
- Himachal Pradesh → Apple, Potato, Wheat, Maize, Ginger
- Rajasthan → Bajra, Jowar, Wheat, Mustard, Groundnut
- Nashik Maharashtra → Grapes, Onion, Tomato, Wheat
- Buldhana Maharashtra → Cotton, Soybean, Jowar, Tur
- Nagpur Maharashtra → Orange, Cotton, Soybean

Return ONLY valid JSON, no markdown, no extra text:
{{
  "validated_crops": ["Crop1", "Crop2", "Crop3"],
  "corrections_made": true,
  "removed_crops": ["crop - reason"],
  "added_crops": ["crop - reason"],
  "location_notes": "One sentence about {location}'s agriculture and climate"
}}"""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are an expert agronomist with global crop knowledge. Return only valid JSON."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=512,
            temperature=0.2,
        )
        text = response.choices[0].message.content.strip()
        text = text.replace("```json", "").replace("```", "").strip()
        # Extract JSON if wrapped in other text
        if "{" in text:
            start = text.index("{")
            end = text.rindex("}") + 1
            text = text[start:end]
        result = json.loads(text)
        return result
    except Exception as e:
        return {"validated_crops": ml_crops, "corrections_made": False,
                "location_notes": "", "removed_crops": [], "added_crops": [], "error": str(e)}


# ── Farming Plan Generation ───────────────────────────────────────────────────

def generate_farming_plan(location_info: dict, weather_data: dict, soil_data: dict,
                           top_crops: list, regional_context: dict = None):
    """Generate a detailed crop-specific day-by-day farming plan using Groq LLaMA."""

    client = _get_client()

    # Use the first (selected) crop only
    selected_crop = top_crops[0] if top_crops else "Wheat"

    # Look up crop-specific agronomic profile
    profile = get_crop_profile(selected_crop)

    if not client:
        return _mock_farming_plan(selected_crop, profile)

    location = location_info.get("location", "India")

    system_msg = (
        f"You are an expert agronomist and AI Farming Assistant. "
        f"You generate detailed, practical, day-by-day farming plans SPECIFIC to the crop and location provided. "
        f"Every detail — sowing method, irrigation schedule, fertilizer doses, pest monitoring — must be accurate for {selected_crop}. "
        "Return only valid JSON — no markdown, no code blocks, no extra text."
    )

    # Build crop-specific prompt section
    if profile:
        crop_context = f"""
CROP-SPECIFIC AGRONOMIC DATA FOR {profile['name'].upper()} — USE EXACTLY THESE DETAILS:
- Total Duration: {profile['total_days']} days (DO NOT change this)
- Sowing Season: {profile['sowing_season']}
- Sowing Method: {profile['sowing_method']}
- Seed Rate: {profile['seed_rate']}
- Phases to cover: {', '.join(profile['phases'])}
- Phase Day Ranges: {profile['phase_durations']}
- Irrigation Schedule: {profile['irrigation']}
- Fertilizer Program: {profile['fertilizer']}
- Key Pests/Diseases to monitor: {profile['key_pests']}
- Harvest Indicator: {profile['harvest_indicator']}
- Special Notes: {profile['special_notes']}
"""
    else:
        crop_context = f"\nCrop: {selected_crop}\n"

    user_content = f"""Generate a DETAILED, DAY-BY-DAY farming plan for {selected_crop} ONLY.

Location: {location}
Current Weather: temperature={weather_data.get('temperature')}°C, rainfall={weather_data.get('rainfall')}mm, humidity={weather_data.get('humidity')}%
Soil: N={soil_data.get('N')}, P={soil_data.get('P')}, K={soil_data.get('K')}, pH={soil_data.get('pH')}
{crop_context}"""

    if regional_context and regional_context.get("region_notes"):
        user_content += f"\nRegional Context: {regional_context.get('region_notes')}"
        if regional_context.get("best_season"):
            user_content += f"\nBest Season: {regional_context.get('best_season')}"
        if regional_context.get("local_varieties"):
            user_content += f"\nLocal Varieties: {', '.join(regional_context.get('local_varieties', []))}"
        if regional_context.get("gi_tag"):
            user_content += "\nThis crop has a GI tag in this region — mention it in the plan."

    user_content += f"""

Return ONLY this JSON structure, no markdown, no extra text:
{{
  "crop": "{selected_crop}",
  "total_days": {profile['total_days'] if profile else 120},
  "crop_summary": "2-sentence summary of why {selected_crop} suits this soil and location",
  "phases": [
    {{
      "phase": "Phase Name (use exact phase names from crop data above)",
      "week_range": "Week X-Y",
      "days": [
        {{
          "day": <integer matching the phase day range above>,
          "tasks": ["Specific task with exact quantity/method for {selected_crop}", "Task 2", "Task 3"],
          "notes": "Crop-specific practical tip",
          "priority": "high/medium/low"
        }}
      ]
    }}
  ],
  "alerts": ["Crop-specific alert 1", "Crop-specific alert 2", "Crop-specific alert 3"]
}}

STRICT REQUIREMENTS:
- total_days MUST be {profile['total_days'] if profile else 120} — do not change
- Phase names MUST match the crop profile phases listed above
- Day numbers MUST fall within the correct phase day range
- Tasks MUST be specific to {selected_crop} — no generic advice
- Irrigation tasks MUST follow the exact schedule from the crop data
- Fertilizer tasks MUST use the exact doses from the crop data
- Include at least 5 phases with 3–5 activity days each
- Alerts must be specific to {selected_crop} pests/diseases
"""

    try:
        text = _call_groq([
            {"role": "system", "content": system_msg},
            {"role": "user", "content": user_content}
        ], max_tokens=4096)

        text = text.replace("```json", "").replace("```", "").strip()
        if "{" in text:
            start = text.index("{")
            end = text.rindex("}") + 1
            text = text[start:end]
        result = json.loads(text)
        # Always enforce correct total_days from profile
        if profile:
            result["total_days"] = profile["total_days"]
        return result

    except Exception as e:
        return _mock_farming_plan(selected_crop, profile)


# ── Chatbot ───────────────────────────────────────────────────────────────────

def chat_with_assistant(message: str, history: list = None, context: dict = None) -> str:
    """Farming assistant chatbot powered by Groq LLaMA."""

    client = _get_client()
    if not client:
        return (
            "KrishiBot is not configured. Please add GROQ_API_KEY to backend/.env "
            "and restart the server."
        )

    system_content = """You are KrishiBot, an expert AI Farming Assistant with knowledge of agriculture across India and the world.
You help farmers with:
- Crop selection based on soil (N, P, K, pH), weather, and location
- Farming techniques, irrigation, fertilizer recommendations
- Plant disease identification and treatment
- Weather impact on crops and precautions
- Region-specific crops: Kashmir (Apple, Saffron), Kerala (Coconut, Rubber), Punjab (Wheat, Rice), Maharashtra (Grapes, Orange, Mango), Himachal (Apple, Potato)
- GI-tagged crops and their cultivation best practices
- Pest management using IPM (Integrated Pest Management)
- Organic farming and sustainable agriculture

Guidelines:
- Give practical, actionable advice specific to the farmer's location
- Use simple language a farmer can understand
- Include specific quantities, timings, and methods when relevant
- Keep responses concise but complete
- Respond in the same language the user writes in (Hindi, Marathi, English, or any regional language)
"""

    if context:
        location = context.get("location", "")
        if location:
            system_content += f"\nUser's location: {location}"
        n = context.get("N", "")
        if n:
            system_content += f"\nUser's soil: N={n}, P={context.get('P')}, K={context.get('K')}, pH={context.get('pH')}"

    messages = [{"role": "system", "content": system_content}]

    history = history or []
    for msg in history[-10:]:
        if hasattr(msg, 'role'):
            role_val, content_val = msg.role, msg.content
        else:
            role_val = msg.get("role", "user")
            content_val = msg.get("content", "")
        groq_role = "user" if role_val == "user" else "assistant"
        messages.append({"role": groq_role, "content": content_val})

    messages.append({"role": "user", "content": message})

    try:
        return _call_groq(messages, max_tokens=1024)
    except Exception as e:
        return f"Sorry, I couldn't process your question right now. Please try again. (Error: {str(e)})"


# ── Mock fallback ─────────────────────────────────────────────────────────────

def _mock_farming_plan(crop_name: str = "Wheat", profile: dict = None) -> dict:
    """Crop-aware mock fallback plan when Groq is unavailable."""
    name = profile["name"] if profile else crop_name
    total_days = profile["total_days"] if profile else 120
    phases = profile["phases"] if profile else ["Land Preparation", "Sowing", "Vegetative Growth", "Flowering", "Harvest"]
    sowing = profile["sowing_method"] if profile else "Line sowing, 4 cm depth"
    seed_rate = profile["seed_rate"] if profile else "As per recommendation"
    irrigation = profile["irrigation"] if profile else "Irrigate at critical growth stages"
    fertilizer = profile["fertilizer"] if profile else "Apply NPK as per soil test"
    pests = profile["key_pests"] if profile else "Monitor regularly for pests and diseases"
    harvest_indicator = profile["harvest_indicator"] if profile else "Harvest at maturity"

    # Calculate phase day ranges evenly
    phase_count = len(phases)
    days_per_phase = total_days // phase_count

    plan_phases = []
    for i, phase_name in enumerate(phases):
        start_day = i * days_per_phase + 1
        end_day = (i + 1) * days_per_phase if i < phase_count - 1 else total_days
        week_start = (start_day // 7) + 1
        week_end = (end_day // 7) + 1

        if i == 0:  # Land Prep / Establishment
            days = [
                {"day": start_day, "tasks": [f"Deep plowing 20–25 cm", f"Soil testing and pH correction"], "notes": f"Prepare field for {name}", "priority": "high"},
                {"day": start_day + 3, "tasks": ["Apply farmyard manure (5 tonnes/acre)", "Final leveling"], "notes": "Use well-decomposed FYM only", "priority": "high"},
                {"day": start_day + 7, "tasks": [f"Seed treatment: {seed_rate}", f"Sowing method: {sowing[:60]}"], "notes": "Treat seed before sowing", "priority": "high"},
            ]
        elif i == phase_count - 1:  # Harvest
            days = [
                {"day": end_day - 14, "tasks": [f"Check harvest indicator: {harvest_indicator[:80]}"], "notes": "Do not harvest early — reduces quality", "priority": "high"},
                {"day": end_day - 7, "tasks": ["Arrange harvesting equipment/labor", "Check weather forecast"], "notes": "Harvest in dry weather only", "priority": "high"},
                {"day": end_day, "tasks": ["Harvest and dry produce", "Store in clean dry bags", "Plan next crop rotation"], "notes": "Maintain moisture levels for storage", "priority": "medium"},
            ]
        elif i == 1:  # Early growth
            mid = (start_day + end_day) // 2
            days = [
                {"day": start_day + 5, "tasks": [f"First fertilizer dose: {fertilizer[:80]}"], "notes": "Apply at correct growth stage", "priority": "high"},
                {"day": mid, "tasks": ["First weeding — critical for yield", "Scout for early pest damage"], "notes": f"Watch for: {pests[:60]}", "priority": "high"},
                {"day": end_day - 5, "tasks": ["Second weeding if required", "Assess crop stand and health"], "notes": "Thin or gap-fill as needed", "priority": "medium"},
            ]
        else:  # Middle phases
            mid = (start_day + end_day) // 2
            days = [
                {"day": start_day + 3, "tasks": [f"Irrigation as per schedule: {irrigation[:80]}"], "notes": "Do not miss critical irrigation", "priority": "high"},
                {"day": mid, "tasks": ["Pest and disease monitoring", f"Spray if threshold crossed: {pests[:50]}"], "notes": "Use recommended pesticide doses only", "priority": "high"},
                {"day": end_day - 5, "tasks": ["Apply top dress fertilizer if needed", "Record observations in field diary"], "notes": "Adjust nutrition based on crop color", "priority": "medium"},
            ]

        plan_phases.append({
            "phase": phase_name,
            "week_range": f"Week {week_start}–{week_end}",
            "days": days
        })

    return {
        "crop": name,
        "total_days": total_days,
        "crop_summary": f"{name} is suited to your soil and climate conditions. Follow this {total_days}-day plan for best results.",
        "phases": plan_phases,
        "alerts": [
            f"Monitor for {name}-specific pests: {pests[:80]}",
            f"Harvest indicator: {harvest_indicator[:80]}",
            "Keep a field diary to record all inputs and observations.",
            "Connect to internet and add GROQ_API_KEY for a fully detailed AI-generated plan."
        ]
    }


# ── Multilingual Chat with Action Plans ──────────────────────────────────────

def chat_with_assistant_multilingual(message: str, history: list = None, context: dict = None) -> dict:
    """
    Farming assistant chatbot with language detection and action plan generation.
    Returns: {
        "reply": "AI answer in same language",
        "language": "detected language",
        "plan": [{"title": "Step", "description": "Details"}],
        "plan_title": "Action Plan title in same language"
    }
    """
    
    client = _get_client()
    if not client:
        return {
            "reply": "KrishiBot is not configured. Please add GROQ_API_KEY to backend/.env",
            "language": "English",
            "plan": [],
            "plan_title": "Action Plan"
        }

    # Step 1: Detect language
    detect_prompt = f"""Detect the language of this text and return ONLY the language name in English.
Text: "{message}"

Return only one word: English, Hindi, Marathi, Punjabi, Tamil, Telugu, Bengali, Gujarati, Kannada, Malayalam, or Other."""

    try:
        detected_language = _call_groq([
            {"role": "system", "content": "You are a language detection expert. Return only the language name."},
            {"role": "user", "content": detect_prompt}
        ], max_tokens=10, temperature=0.1).strip()
    except:
        detected_language = "English"

    # Step 2: Generate answer in the same language
    system_content = f"""You are KrishiBot, an expert AI Farming Assistant with knowledge of agriculture across India and the world.

CRITICAL INSTRUCTION: The user asked their question in {detected_language}. You MUST respond in {detected_language} language.

You help farmers with:
- Crop selection based on soil, weather, and location
- Farming techniques, irrigation, fertilizer recommendations
- Plant disease identification and treatment
- Weather impact on crops and precautions
- Region-specific crops and GI-tagged crops
- Pest management using IPM
- Organic farming and sustainable agriculture

Guidelines:
- Give practical, actionable advice specific to the farmer's location
- Use simple language a farmer can understand
- Include specific quantities, timings, and methods when relevant
- Keep responses concise but complete (3-5 sentences)
- RESPOND IN {detected_language} LANGUAGE - this is mandatory!
"""

    if context:
        location = context.get("location", "")
        if location:
            system_content += f"\nUser's location: {location}"

    messages = [{"role": "system", "content": system_content}]
    
    # Add history
    history = history or []
    for msg in history[-10:]:
        if hasattr(msg, 'role'):
            role_val, content_val = msg.role, msg.content
        else:
            role_val = msg.get("role", "user")
            content_val = msg.get("content", "")
        groq_role = "user" if role_val == "user" else "assistant"
        messages.append({"role": groq_role, "content": content_val})

    messages.append({"role": "user", "content": message})

    try:
        answer = _call_groq(messages, max_tokens=1024, temperature=0.7)
    except Exception as e:
        answer = f"Sorry, I couldn't process your question right now. (Error: {str(e)})"

    # Step 3: Generate action plan in the same language
    plan_prompt = f"""Based on this farming question and answer, create a step-by-step action plan.

Question ({detected_language}): {message}
Answer ({detected_language}): {answer}

Create a practical action plan with 4-6 steps. Each step should have:
- A short title (2-4 words) in {detected_language}
- A detailed description (1-2 sentences) in {detected_language}

CRITICAL RULES:
1. Write EVERYTHING in {detected_language} language
2. Do NOT use English words
3. Do NOT mix languages
4. The plan_title must be in {detected_language}
5. All step titles must be in {detected_language}
6. All step descriptions must be in {detected_language}

Examples for Marathi:
- plan_title: "कृती योजना" (NOT "Action Plan")
- title: "जमीन तयारी" (NOT "Land Preparation")
- description: "जमिनीची तयारी करून..." (NOT "Prepare the land...")

Return ONLY valid JSON, no markdown, no extra text:
{{
  "plan_title": "कृती योजना (in {detected_language})",
  "steps": [
    {{"title": "पहिली पायरी (in {detected_language})", "description": "तपशीलवार वर्णन (in {detected_language})"}},
    {{"title": "दुसरी पायरी (in {detected_language})", "description": "तपशीलवार वर्णन (in {detected_language})"}}
  ]
}}

Remember: EVERYTHING must be in {detected_language} language!"""

    try:
        plan_response = _call_groq([
            {"role": "system", "content": f"You are an expert agronomist. You MUST create action plans ONLY in {detected_language} language. Do NOT use English. Return only valid JSON."},
            {"role": "user", "content": plan_prompt}
        ], max_tokens=1536, temperature=0.3)
        
        # Clean response
        plan_response = plan_response.replace("```json", "").replace("```", "").strip()
        if "{" in plan_response:
            start = plan_response.index("{")
            end = plan_response.rindex("}") + 1
            plan_response = plan_response[start:end]
        
        plan_data = json.loads(plan_response)
        plan_title = plan_data.get("plan_title", "Action Plan")
        plan_steps = plan_data.get("steps", [])
        
    except Exception as e:
        # Fallback plan in the detected language
        fallback_titles = {
            "English": "Action Plan",
            "Hindi": "कार्य योजना",
            "Marathi": "कृती योजना",
            "Punjabi": "ਕਾਰਜ ਯੋਜਨਾ",
            "Tamil": "செயல் திட்டம்",
            "Telugu": "కార్య ప్రణాళిక",
            "Bengali": "কর্ম পরিকল্পনা",
            "Gujarati": "કાર્ય યોજના",
            "Kannada": "ಕ್ರಿಯಾ ಯೋಜನೆ",
            "Malayalam": "പ്രവർത്തന പദ്ധതി",
        }
        
        fallback_steps = {
            "English": [
                {"title": "Step 1", "description": "Follow the advice provided above"},
                {"title": "Step 2", "description": "Monitor the results regularly"},
                {"title": "Step 3", "description": "Adjust based on observations"}
            ],
            "Hindi": [
                {"title": "पहला कदम", "description": "ऊपर दी गई सलाह का पालन करें"},
                {"title": "दूसरा कदम", "description": "नियमित रूप से परिणामों की निगरानी करें"},
                {"title": "तीसरा कदम", "description": "अवलोकन के आधार पर समायोजित करें"}
            ],
            "Marathi": [
                {"title": "पहिली पायरी", "description": "वर दिलेल्या सल्ल्याचे पालन करा"},
                {"title": "दुसरी पायरी", "description": "नियमितपणे निकालांचे निरीक्षण करा"},
                {"title": "तिसरी पायरी", "description": "निरीक्षणांवर आधारित समायोजित करा"}
            ],
        }
        
        plan_title = fallback_titles.get(detected_language, "Action Plan")
        plan_steps = fallback_steps.get(detected_language, fallback_steps["English"])

    return {
        "reply": answer,
        "language": detected_language,
        "plan": plan_steps,
        "plan_title": plan_title
    }
