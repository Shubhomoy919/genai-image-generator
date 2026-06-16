from image_generator import generate_image

prompt = input("Enter image prompt: ")

try:
    image_path = generate_image(prompt)

    print("\nImage generated successfully!")
    print(f"Saved at: {image_path}")

except Exception as e:
    print("Unable to connect to Hugging Face API.")
    print(f"Error: {e}")