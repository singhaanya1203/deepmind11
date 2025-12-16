def build_prompt(mood, stress, time, activities):
    return f"""
You are a non-medical mental wellness assistant.
Do NOT give medical advice or diagnosis.

User details:
- Current mood: {mood}
- Stress level: {stress}
- Time available today: {time}
- Preferred activities: {activities}

Create:
1. Morning routine
2. Afternoon routine
3. Evening routine
4. One mindfulness or relaxation tip
5. One short encouraging message

Keep tone gentle, positive, and practical.
"""
