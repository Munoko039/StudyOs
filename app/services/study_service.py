def process_study_topic(topic: str, difficulty: str, hours_available: int):

    # Base curriculum blocks
    blocks = {
        "foundation": [
            "Core definitions and terminology",
            "Basic concept mapping"
        ],
        "practice": [
            "Guided examples",
            "Structured problem solving"
        ],
        "advanced": [
            "Complex problem solving",
            "Edge case analysis",
            "Exam-level questions"
        ]
    }

    # Difficulty mapping
    difficulty_map = {
        "easy": ["foundation"],
        "intermediate": ["foundation", "practice"],
        "hard": ["foundation", "practice", "advanced"]
    }

    selected_blocks = difficulty_map.get(difficulty, difficulty_map["intermediate"])

    # Build plan dynamically
    plan = []
    for block in selected_blocks:
        plan.extend(blocks[block])

    # Time scaling logic (simple but effective)
    if hours_available <= 3:
        plan = plan[:3]
    elif hours_available <= 6:
        plan = plan[:5]
    else:
        plan = plan

    return {
        "topic": topic,
        "difficulty": difficulty,
        "hours_available": hours_available,
        "estimated_steps": len(plan),
        "plan": plan,
        "status": "smart_generated"
    }