def build_prompt(caption):
    return f"""
You are a professional content writer.

Rewrite the caption below into EXACTLY five premium content styles.

STRICT RULES:
- Follow the format EXACTLY
- Do NOT add extra text
- Do NOT repeat labels
- Do NOT explain anything
- Keep language natural, high-quality, and sensible

FORMAT (do not change labels):

[VIRAL]
<engaging, scroll-stopping version>

[SHORT]
<short, punchy version under 10 words>

[EMOTIONAL]
<deeply relatable, human version>

[PROFESSIONAL]
<polished, business/LinkedIn-ready version>

[INSPIRATIONAL]
<classy, calm, motivational version>

Caption:
"{caption}"
"""
