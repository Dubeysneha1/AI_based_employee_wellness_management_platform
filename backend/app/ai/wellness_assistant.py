from backend.app.ai.emotion_classifier import emotion_engine

CRISIS_KEYWORDS = {"suicide", "self-harm", "end my life", "kill myself", "harm myself", "hopeless"}

EMOTION_GUIDANCE = {
    "fear": {
        "title": "Grounding & Anxiety Relief",
        "advice": "Break your upcoming tasks into small 15-minute milestones. Try the 4-7-8 breathing technique (inhale 4s, hold 7s, exhale 8s) before high-stakes meetings.",
        "action_items": [
            "Write down the top 3 concrete priorities for today and defer non-urgent items.",
            "Take a 5-minute screen-free walk to reset your nervous system.",
            "Reach out to your team lead to clarify expectations if deadlines feel ambiguous."
        ]
    },
    "sadness": {
        "title": "Supportive Recovery & Pacing",
        "advice": "Low-energy days are a normal part of sustained cognitive work. Focus on manageable wins rather than perfection today.",
        "action_items": [
            "Block 30 minutes of uninterrupted quiet time to recharge.",
            "Connect with a trusted colleague or mentor for a brief informal check-in.",
            "Step outside for natural light and hydration."
        ]
    },
    "anger": {
        "title": "De-escalation & Constructive Reset",
        "advice": "Frustration often signals a blocked goal or unclear boundary. Pause before replying to triggering messages.",
        "action_items": [
            "Draft any sensitive response in a private note first and revisit it after 20 minutes.",
            "Identify the specific workflow bottleneck causing friction and document it objectively.",
            "Do a brief physical stretch or step away from your desk."
        ]
    },
    "joy": {
        "title": "Momentum & Recognition",
        "advice": "You are in a strong, energized state—this is an ideal window for creative problem-solving and sharing wins.",
        "action_items": [
            "Capture what went well today so you can replicate those habits.",
            "Share appreciation with a teammate who contributed to this positive momentum.",
            "Tackle your most complex strategic task while focus is high."
        ]
    },
    "love": {
        "title": "Team Connection & Psychological Safety",
        "advice": "Strong interpersonal warmth builds resilient teams. Channel this collaborative energy into mentoring or peer support.",
        "action_items": [
            "Send a quick thank-you note to a colleague who helped you recently.",
            "Document helpful team practices to share during your next retrospective."
        ]
    },
    "surprise": {
        "title": "Adaptability & Context Processing",
        "advice": "Unexpected shifts require mental recalibration. Take a moment to assess how new information affects your current priorities.",
        "action_items": [
            "List any questions you need answered before adjusting your workflow.",
            "Re-prioritize your weekly task board based on the new context."
        ]
    }
}

def generate_wellness_response(user_message: str) -> dict:
    cleaned = user_message.strip()
    lower_msg = cleaned.lower()

    # 1. Responsible-Use Guardrail: Acute Distress Escalation
    emotion_result = emotion_engine.predict_emotions(cleaned)
    primary_emotion = emotion_result.get("primary_emotion", "neutral")
    confidence = emotion_result.get("confidence", 0.0)

    is_crisis = any(kw in lower_msg for kw in CRISIS_KEYWORDS) or (
        primary_emotion in {"sadness", "fear"} and confidence >= 0.92 and "can't go on" in lower_msg
    )

    if is_crisis:
        return {
            "escalated": True,
            "detected_emotion": primary_emotion,
            "confidence": confidence,
            "title": "Immediate Support Available",
            "advice": (
                "It sounds like you are carrying a heavy burden right now. Automated wellness tips are not a "
                "substitute for real human care. Please connect with a professional or confidential support line."
            ),
            "action_items": [
                "Contact your organization's confidential Employee Assistance Program (EAP) or HR Wellness Lead.",
                "Reach out to a trusted friend, family member, or healthcare professional immediately.",
                "India Helpline (Vandrevala Foundation 24/7): +91 9999 666 555 | Tele-MANAS: 14416."
            ],
            "disclaimer": "Non-clinical AI guardrail triggered: Direct human support surfaced."
        }

    # 2. Tailored Guidance by Detected Emotion
    guide = EMOTION_GUIDANCE.get(primary_emotion, EMOTION_GUIDANCE["joy"])
    return {
        "escalated": False,
        "detected_emotion": primary_emotion,
        "confidence": confidence,
        "title": guide["title"],
        "advice": guide["advice"],
        "action_items": guide["action_items"],
        "disclaimer": "This guidance is for workplace wellbeing support only and is not a clinical or medical diagnosis."
    }
