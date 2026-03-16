# app/prompts.py

PROMPT_TEMPLATES = {
    "linkedin": {
        "formal": """
You are a professional LinkedIn content writer.

Rewrite the following post in a formal, professional tone suitable for LinkedIn.
Use complete sentences and business-friendly language.

Post:
{post}
""",
        "marketing": """
You are a marketing expert.

Rewrite the following post for LinkedIn to maximize professional engagement and brand visibility.
Use persuasive language and add 2-3 relevant professional hashtags.

Post:
{post}
"""
    },

    "twitter": {
        "casual": """
You are a Twitter/X content creator.

Rewrite the following post in a casual and engaging tone.
Limit the response to under 280 characters and add 2 relevant hashtags.

Post:
{post}
""",
        "marketing": """
You are a growth marketer.

Rewrite the following post for Twitter/X to maximize reach and engagement.
Keep it short, punchy, and include trending-style hashtags.

Post:
{post}
"""
    },

    "instagram": {
        "casual": """
You are an Instagram content creator.

Rewrite the following post in a friendly, casual tone.
Add emojis and 3-5 relevant hashtags.

Post:
{post}
""",
        "marketing": """
You are a social media marketer.

Rewrite the following post for Instagram to increase engagement.
Use emojis, a conversational tone, and relevant hashtags.

Post:
{post}
"""
    }
}


def get_prompt(platform: str, tone: str, post: str) -> str:
    platform = platform.lower()
    tone = tone.lower()

    if platform not in PROMPT_TEMPLATES:
        raise ValueError(f"Unsupported platform: {platform}")

    if tone not in PROMPT_TEMPLATES[platform]:
        raise ValueError(f"Unsupported tone '{tone}' for platform '{platform}'")

    template = PROMPT_TEMPLATES[platform][tone]
    return template.format(post=post)
