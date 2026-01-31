import os
import google.generativeai as genai
from dotenv import load_dotenv
import time

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

print(f"--- API KEY DIAGNOSTIC ---")
print(f"Key starts with: {api_key[:10]}...")

genai.configure(api_key=api_key)

# Get the actual names from list_models
print("\nFETCHING LIST OF MODELS FROM GOOGLE...")
actual_models = []
try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            actual_models.append(m.name)
    print(f"Found {len(actual_models)} compatible models.")
except Exception as e:
    print(f"FAILED TO LIST MODELS: {e}")
    exit()

print("\nTESTING GENERATION ON TOP MODELS:")
for m_name in actual_models[:5]: # Test first 5 models
    print(f"Testing {m_name}...", end=" ", flush=True)
    try:
        model = genai.GenerativeModel(m_name)
        response = model.generate_content("Say 'OK'")
        print(f"SUCCESS: {response.text.strip()}")
        # If we find one that works, we stop
        print(f"\n✅ RECOMMENDED MODEL: {m_name}")
        exit()
    except Exception as e:
        error_msg = str(e)
        if "429" in error_msg:
            print("FAILED (Quota Exceeded)")
        else:
            print(f"FAILED ({error_msg[:40]}...)")
    time.sleep(1)

print("\n❌ No models currently responding. This usually means the API key is valid but the quota is fully exhausted for all models today.")
