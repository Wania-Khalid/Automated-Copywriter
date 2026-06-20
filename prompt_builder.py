def build_prompt(product_name, platform, tone):

    platform = platform.lower().strip()

    platform_rules_map = {
        "instagram": "Keep it short, engaging, hashtag-friendly.",
        "linkedin": "Make it professional and business-oriented.",
        "email": "Make it persuasive and structured."
    }

    platform_rules = platform_rules_map.get(
        platform,
        "Follow general marketing best practices."
    )

    prompt = f"""
You are an expert marketing copywriter.

Generate marketing copy for the product below.

PRODUCT:
{product_name}

PLATFORM:
{platform}

TONE:
{tone}

PLATFORM RULES:
{platform_rules}

IMPORTANT:

Return ONLY valid JSON.

Do NOT add explanations.
Do NOT add markdown.
Do NOT add code fences.
Do NOT add extra text.
IMPORTANT CTA RULE:
 CTA must be a short call-to-action only
 Do NOT include hashtags in CTA
 CTA must not exceed 6 words
HASHTAGS RULE:
Hashtags must ONLY be included in body OR omitted
Never include hashtags in CTA
This output will be used in a UI. Keep each field clean and independent.

{{
    "headline": "",
    "body": "",
    "cta": ""
}}

Generate compelling marketing content.
"""

    return prompt.strip()