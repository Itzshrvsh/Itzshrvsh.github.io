import os
import json
import requests
import re

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"

TEMPLATES_DIR = "templates"
SITE_DIR = "site"
APPS_DIR = os.path.join(SITE_DIR, "apps")
IMAGES_DIR = "images"

def call_ollama(prompt):
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "format": "json"
    }
    try:
        response = requests.post(OLLAMA_URL, json=payload)
        response.raise_for_status()
        raw_response = response.json().get("response", "{}")
        # Ensure we can parse the nested JSON string
        return json.loads(raw_response)
    except Exception as e:
        print(f"Error calling Ollama: {e}")
        return {}

def generate_app_metadata(app_filename):
    app_name = os.path.splitext(app_filename)[0]
    prompt = f"""
    Act as a professional app store curator. Generate professional metadata for an Android app named '{app_name}'.
    Respond in JSON format with the following keys:
    - name: The professional name of the app.
    - category: A single word category (e.g., Productivity, Games, Social).
    - description: A professional 3-sentence description of the app.
    - features: A list of 4 key features.
    - ad_copy: A short, catchy 1-sentence ad slogan for the app.
    """
    metadata = call_ollama(prompt)
    if not metadata:
        # Fallback if Ollama fails
        metadata = {
            "name": app_name,
            "category": "Utility",
            "description": f"A powerful new Android application named {app_name}.",
            "features": ["User-friendly interface", "High performance", "Secure and private", "Regular updates"],
            "ad_copy": "Experience innovation with our latest app."
        }
    return metadata

def create_app_page(app_filename, metadata):
    with open(os.path.join(TEMPLATES_DIR, "app_template.html"), "r") as f:
        template = f.read()

    # Find image associated with app (matched by filename or default)
    app_base = os.path.splitext(app_filename)[0]
    app_image = f"{app_base}.webp"  # Assuming user uploads as .webp or .png
    if not os.path.exists(os.path.join(IMAGES_DIR, app_image)):
        # Check for .png or .jpg
        for ext in [".png", ".jpg", ".jpeg"]:
            if os.path.exists(os.path.join(IMAGES_DIR, app_base + ext)):
                app_image = app_base + ext
                break
        else:
            app_image = "default_app_icon.png" # Need to create or provide this

    def to_str(val):
        if isinstance(val, list):
            return " ".join([str(v) for v in val])
        return str(val)

    features = metadata.get("features", [])
    if isinstance(features, str):
        features = [features]
    feature_list_html = "".join([f"<li>{to_str(f)}</li>" for f in features])

    content = template.replace("{{APP_NAME}}", to_str(metadata.get("name", app_base)))
    content = content.replace("{{APP_IMAGE}}", to_str(app_image))
    content = content.replace("{{CATEGORY}}", to_str(metadata.get("category", "General")))
    content = content.replace("{{DESCRIPTION}}", to_str(metadata.get("description", "")))
    content = content.replace("{{APK_FILE}}", to_str(app_filename))
    content = content.replace("{{FEATURE_LIST}}", feature_list_html)

    app_page_path = os.path.join(APPS_DIR, f"{app_base}.html")
    if not os.path.exists(APPS_DIR):
        os.makedirs(APPS_DIR)
        
    with open(app_page_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    return app_page_path

def update_index_page():
    with open(os.path.join(TEMPLATES_DIR, "index_template.html"), "r", encoding="utf-8") as f:
        template = f.read()

    def to_str(val):
        if isinstance(val, list):
            return " ".join([str(v) for v in val])
        return str(val)

    app_cards = []
    metadata_file = os.path.join(SITE_DIR, "metadata.json")
    if os.path.exists(metadata_file):
        with open(metadata_file, "r", encoding="utf-8") as f:
            all_metadata = json.load(f)
    else:
        all_metadata = {}

    for app_id, data in all_metadata.items():
        app_image = data.get("image", "default_app_icon.png")
        name = to_str(data.get("name", app_id))
        category = to_str(data.get("category", "Utility"))
        ad_copy = to_str(data.get("ad_copy", ""))
        
        card = f"""
        <a href="apps/{app_id}.html" class="card">
            <img src="../images/{app_image}" alt="{name}">
            <div class="tag" style="background: var(--secondary); color:#fff; display:inline-block; padding:2px 8px; border-radius:10px; font-size:10px; margin-bottom:5px;">{category}</div>
            <h3>{name}</h3>
            <p>{ad_copy}</p>
        </a>
        """
        app_cards.append(card)

    content = template.replace("<!-- APP_CARDS_PLACEHOLDER -->", "\n".join(app_cards))
    
    with open(os.path.join(SITE_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(content)

def process_new_apk(apk_filename):
    print(f"Processing {apk_filename}...")
    metadata = generate_app_metadata(apk_filename)
    
    # Associate image
    app_base = os.path.splitext(apk_filename)[0]
    app_image = "default_app_icon.png"
    for ext in [".webp", ".png", ".jpg", ".jpeg"]:
        if os.path.exists(os.path.join(IMAGES_DIR, app_base + ext)):
            app_image = app_base + ext
            break
    metadata["image"] = app_image

    # Save metadata
    metadata_file = "site/metadata.json"
    if os.path.exists(metadata_file):
        with open(metadata_file, "r") as f:
            all_metadata = json.load(f)
    else:
        all_metadata = {}
    
    all_metadata[app_base] = metadata
    with open(metadata_file, "w") as f:
        json.dump(all_metadata, f, indent=4)

    create_app_page(apk_filename, metadata)
    update_index_page()
    print(f"Successfully processed {apk_filename}")

if __name__ == "__main__":
    # Test
    # process_new_apk("SampleApp.apk")
    pass
