import json
import torch
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import nltk
from nltk.tokenize import sent_tokenize

nltk.download("punkt", quiet=True)

MODEL_NAME = "google/flan-t5-large"
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME).to(DEVICE)
model.eval()

# --- Helper to generate model output ---
def generate_response(prompt: str, max_tokens: int = 200) -> str:
    inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=512).to(DEVICE)
    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=max_tokens,
            temperature=0.7,
            top_p=0.9,
            do_sample=True,
        )
    return tokenizer.decode(outputs[0], skip_special_tokens=True).strip()


# --- Django View ---
@csrf_exempt
@require_POST
def skeptical_analysis(request):
    try:
        payload = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON."}, status=400)

    # Either URL text (already fetched externally) or raw content
    content = payload.get("content", "").strip()
    if not content:
        return JsonResponse({"error": "'content' field is required."}, status=400)
    if len(content) < 50:
        return JsonResponse({"error": "Content too short. Provide at least 50 characters."}, status=400)

    try:
        # Generate the 4 required sections
        core_claims_prompt = f"Read the following article and list 3-5 main factual claims:\n\n{content}\n\nClaims:"
        tone_prompt = f"Analyze the tone and language style of this article. Is it neutral, persuasive, emotional, or biased?\n\n{content}\n\nTone Analysis:"
        red_flags_prompt = f"Identify possible red flags in this article's reporting such as bias, missing data, anonymous sources, or lack of opposing views:\n\n{content}\n\nRed Flags:"
        questions_prompt = f"Suggest 3-4 specific questions a reader should ask to verify the accuracy of this article:\n\n{content}\n\nVerification Questions:"

        core_claims = generate_response(core_claims_prompt, max_tokens=120)
        tone_analysis = generate_response(tone_prompt, max_tokens=80)
        red_flags = generate_response(red_flags_prompt, max_tokens=120)
        verification_questions = generate_response(questions_prompt, max_tokens=100)

        # Markdown-style report
        report = f"""
# Critical Analysis Report

### Core Claims
{core_claims}

### Language & Tone Analysis
{tone_analysis}

### Potential Red Flags
{red_flags}

### Verification Questions
{verification_questions}
"""

        return JsonResponse({"status": "success", "report": report})

    except Exception as e:
        print(f"Analysis error: {e}")
        return JsonResponse({"error": "Unexpected error during analysis."}, status=500)
