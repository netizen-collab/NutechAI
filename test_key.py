import os
from dotenv import load_dotenv
from google import genai

# 1. Force reload the .env file
load_dotenv(override=True)

api_key = os.getenv("GEMINI_API_KEY")

print("\n--- KEY DIAGNOSTIC ---")

if not api_key:
    print("❌ ERROR: No API Key found.")
else:
    print(f"✅ Key Found! ({api_key[:5]}...{api_key[-4:]})")

    print("\n--- 1. LISTING AVAILABLE MODELS ---")
    try:
        client = genai.Client(api_key=api_key)
        
        # We will list models to see exactly what your key can access
        available_models = []
        for m in client.models.list():
            # We only care about models that can generate content
            if "generateContent" in m.supported_actions:
                name = m.name.split("/")[-1] # Remove 'models/' prefix if present
                print(f"  • Found: {name}")
                available_models.append(name)
        
        print("\n--- 2. SELECTING MODEL ---")
        # STRICTLY prioritize 1.5-flash to avoid 429 Quota errors on 2.0
        model_to_use = None
        
        if "gemini-1.5-flash" in available_models:
            model_to_use = "gemini-1.5-flash"
        elif "gemini-1.5-flash-001" in available_models:
            model_to_use = "gemini-1.5-flash-001"
        else:
            # Fallback: If 1.5 isn't found, try 1.0 or whatever is there, but avoid 2.0 if possible
            print("⚠️ 1.5-Flash not explicitly found in list. Using first available...")
            if available_models:
                model_to_use = available_models[0]

        print(f"  👉 Decided to use: {model_to_use}")

        print("\n--- 3. CONNECTION TEST ---")
        if model_to_use:
            response = client.models.generate_content(
                model=model_to_use, 
                contents="Hello, do you work?"
            )
            print(f"✅ SUCCESS! The API is working.")
            print(f"   AI Reply: {response.text}")
        else:
             print("❌ ERROR: No suitable model found.")

    except Exception as e:
        print(f"❌ ERROR: {e}")