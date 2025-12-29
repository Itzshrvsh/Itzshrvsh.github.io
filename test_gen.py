from scripts.generator import process_new_apk
import os

# Create dummy APK for testing
if not os.path.exists("apks"):
    os.makedirs("apks")

with open("apks/FitnessTracker.apk", "w") as f:
    f.write("dummy content")

# Test processing
try:
    process_new_apk("FitnessTracker.apk")
    print("Test successful!")
except Exception as e:
    print(f"Test failed: {e}")
