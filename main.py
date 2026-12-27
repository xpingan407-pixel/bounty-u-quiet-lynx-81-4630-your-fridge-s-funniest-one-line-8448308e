import os

# Create /output directory if it doesn't exist
os.makedirs("/output", exist_ok=True)  # sandbox root

# Write the exact text into /output/entry.txt
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("You hide the good parmesan behind the milk like I am a guest, eat cold leftovers over the sink, then shut my door with your elbow and ask me to hold the shame off.")