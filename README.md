# My First Project - ChatBot

A powerful AI ChatBot powered by **Google Gemini 1.5 Flash**, built with **Streamlit**.

## Features
- **AI Chat**: Conversational AI capable of answering questions, writing code, and more.
- **Image Generation**: Can generate images based on text prompts using Gemini tools.
- **Voice Input**: Supports voice-to-text interaction.
- **File Upload**: capable of analyzing uploaded files (images, text, code, PDFs).

## Project Structure
- `chatt.py`: The main application script.
- `requirements.txt`: Python package dependencies.
- `packages.txt`: System-level dependencies (for deployment).

## Local Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/Ranjithkumartech1130/My_First_Project---ChatBot.git
    cd My_First_Project---ChatBot
    ```

2.  **Create a virtual environment:**
    ```bash
    python -m venv venv
    .\venv\Scripts\activate  # Windows
    # source venv/bin/activate  # Mac/Linux
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up Secrets:**
    *   Create a file named `.env` in the root directory.
    *   Add your Gemini API Key:
        ```
        GEMINI_API_KEY=your_api_key_here
        ```
    *   Alternatively, you can use `.streamlit/secrets.toml`.

5.  **Run the App:**
    ```bash
    streamlit run chatt.py
    ```

## Deployment (Streamlit Cloud)

1.  Push this code to GitHub.
2.  Go to [share.streamlit.io](https://share.streamlit.io/).
3.  Deploy a new app and select this repository.
4.  **Important**: In the Streamlit Cloud "Advanced Settings", go to **Secrets** and add your API key:
    ```toml
    GEMINI_API_KEY = "your_api_key_here"
    ```
