# -----------------------------------------------------------
#     SUPER HEALTH ASSISTANT AGENT – SINGLE PYTHON FILE
# -----------------------------------------------------------
# Features Included:
#  ✓ Diabetes guidance
#  ✓ Detailed diet plans (weight loss, weight gain, muscle gain)
#  ✓ Exercise planner
#  ✓ Heart-health advisor
#  ✓ BP control advice
#  ✓ Cholesterol control
#  ✓ Sleep improvement coach
#  ✓ Stress management
#  ✓ Water / hydration reminder
#  ✓ Basic symptom checker
#  ✓ Medicine reminder agent (local storage)
#  ✓ Healthy daily routine generator
#  ✓ First-aid tips
#  ✓ Home workout (no equipment)
#  ✓ Weather-based advice (dummy)
# -----------------------------------------------------------

import json
import time

# Local memory (your stored reminders etc)
LOCAL_DB = {
    "medicine_reminders": [],
    "symptoms_checked": []
}

# -----------------------------------------------------------
# 1. DIET PLANS
# -----------------------------------------------------------

def diet_plan(option):
    if option == "diabetes":
        return """
🍏 *Diabetic-Friendly Meal Plan*
--------------------------------------
*Breakfast:* Oats + Nuts + 1 Fruit (Apple)
*Lunch:* 2 Chapati + Dal + Sabji + Curd
*Snacks:* Roasted chana / Sprouts
*Dinner:* Roti + Sabji OR Grilled Paneer/Chicken
*Avoid:* Sugar, Soft drinks, White rice
"""
    if option == "weight_loss":
        return """
🔥 *Weight Loss Diet (Indian)*
--------------------------------------
• Morning: Warm water + Lemon  
• Breakfast: Upma / Poha / Oats  
• Lunch: 2 Rotis + Dal + Veg  
• Snacks: Fruits or Nuts  
• Dinner: Soup + Salad  
"""
    if option == "weight_gain":
        return """
🍽 *Weight Gain Diet*
--------------------------------------
• Breakfast: Peanut butter bread + Banana  
• Lunch: Rice + Dal + Paneer  
• Evening: Milkshake  
• Dinner: Chapati + Sabji + Paneer  
"""
    if option == "muscle_gain":
        return """
💪 *Muscle Gain High Protein Diet*
--------------------------------------
• Breakfast: Eggs / Paneer + Oats  
• Lunch: Rice + Dal + Chicken/Panner  
• Pre-workout: Banana  
• Post-workout: Whey / Milk  
• Dinner: Veg + Roti + Paneer  
"""
    return "❌ Unknown diet type."


# -----------------------------------------------------------
# 2. EXERCISE, WORKOUT & FITNESS
# -----------------------------------------------------------

def exercise_plan(option):
    if option == "diabetes":
        return """
🚶 *Exercise Plan for Diabetes*
--------------------------------------
• 30 min Walking (Daily)  
• 15 min Cycling  
• 10 min Stretching  
• 3 Times/Week: Strength training  
"""
    if option == "fat_burn":
        return """
🔥 *Fat Burn Home Workout*
--------------------------------------
• Jumping Jacks – 30 sec  
• High Knees – 30 sec  
• Plank – 20 sec  
• Repeat 3 times  
"""
    if option == "home":
        return """
🏠 *Home Workout (No Equipment)*
--------------------------------------
• Push-ups – 10  
• Squats – 15  
• Plank – 20 sec  
• Mountain climbers – 20 sec  
"""
    if option == "heart":
        return """
❤ *Heart Health Exercises*
--------------------------------------
• Brisk walk – 20 min  
• Yoga breathing  
• Light jogging  
• Avoid extreme weightlifting  
"""
    return "❌ Unknown exercise option."


# -----------------------------------------------------------
# 3. MEDICAL & HEALTH GUIDANCE
# -----------------------------------------------------------

def bp_advice():
    return """
🩺 *Blood Pressure Control Tips*
--------------------------------------
• Reduce salt  
• Walk 30 mins  
• Avoid stress  
• Avoid fried foods  
• Drink more water  
"""

def cholesterol_advice():
    return """
🥗 *Cholesterol Control Plan*
--------------------------------------
• Avoid red meat  
• Use olive oil  
• Eat oats  
• Exercise daily  
"""

def sleep_tips():
    return """
😴 *Sleep Improvement Tips*
--------------------------------------
• Avoid mobile before sleep  
• Fixed sleeping time  
• No caffeine at night  
• Light dinner  
"""

def stress_management():
    return """
🧘 *Stress Management*
--------------------------------------
• 10 min meditation  
• Breathing exercises  
• Walk outside  
• Music therapy  
"""

def daily_routine():
    return """
📅 *Healthy Daily Routine*
--------------------------------------
6AM – Wake up  
6:30 – Walk  
8AM – Breakfast  
1PM – Lunch  
5PM – Fruit snack  
8PM – Dinner  
10PM – Sleep  
"""

def first_aid(topic):
    if topic == "burn":
        return "🔥 Burn First-Aid: Cool water for 10 mins, Do NOT apply ice."
    if topic == "cut":
        return "🩸 Cut First-Aid: Wash, apply pressure, use bandage."
    return "❌ Unknown first-aid topic."


# -----------------------------------------------------------
# 4. SYMPTOM CHECKER
# -----------------------------------------------------------

def symptom_checker(symptom):
    LOCAL_DB["symptoms_checked"].append(symptom)

    if "fever" in symptom:
        return "🌡 Fever detected — Drink water, take rest, paracetamol if needed."
    if "cough" in symptom:
        return "😷 Cough — Warm water, honey, avoid cold drinks."
    if "chest pain" in symptom:
        return "⚠ URGENT: Chest pain can be serious — Visit hospital immediately."