# 🎨 AI Image Generation Studio

## Project Overview

AI Image Generation Studio is a Python-based application that transforms natural language prompts into AI-generated images using an image generation API.

The project demonstrates the integration of Generative AI models with Python applications, enabling users to create visual content from text descriptions.

---

## Features

* Text-to-Image Generation
* AI Image Generation API Integration
* Custom Prompt Input
* Generated Image Saving
* Error Handling
* Environment Variable Security
* Organized Project Structure

---

## Technologies Used

* Python
* Hugging Face API
* Pillow (PIL)
* python-dotenv
* Requests

---

## Project Structure

genai-image-generator/

├── app.py

├── image_generator.py

├── config.py

├── requirements.txt

├── README.md

├── .env.example

├── .gitignore

├── generated_images/

└── screenshots/

---

## Installation

Install dependencies:

pip install -r requirements.txt

Create a .env file:

HF_API_KEY=YOUR_API_KEY

Run the project:

python app.py

---

## Workflow

User Prompt

↓

Image Generation API

↓

Generated Image

↓

Save Image

↓

Display Result

---

## Error Handling

The application includes:

* Invalid API Key Handling
* Network Error Handling
* API Response Validation
* Image Saving Error Handling

---

## Future Enhancements

* Streamlit Web Interface
* Multiple Image Styles
* Aspect Ratio Selection
* Image History
* Download Functionality
* Image Editing Features
* Batch Image Generation

---

## Author

Shubhomoy Sarkar
