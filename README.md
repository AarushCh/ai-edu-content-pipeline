# 🎓 Zeklavya: AI Educational Content Pipeline

Zeklavya is an **agentic workflow** designed to automate the creation of high-quality educational content. It uses a multi-agent system to **Generate**, **Review**, and **Refine** content (explanations + MCQs) for specific grade levels and topics.

## 🚀 Features

-   **Two-Agent Architecture:**
    -   **Generator Agent:** Creates structured drafts (JSON) based on grade/topic.
    -   **Reviewer Agent:** Critiques content for age-appropriateness, clarity, and accuracy.
-   **Auto-Refinement Loop:** If the Reviewer fails a draft, the Generator automatically refines it based on specific feedback.
-   **Streamlit UI:** A clean, interactive dashboard to visualize the generation, review, and refinement stages in real-time.
-   **Model Agnostic:** Currently configured for **NVIDIA Nemotron-3** (via OpenRouter) but easily adaptable to OpenAI (GPT-4) or Google Gemini.

## 🛠️ Tech Stack

-   **Python 3.10+**
-   **Streamlit** (Frontend UI)
-   **OpenAI SDK** (API Client)
-   **OpenRouter** (LLM Provider)

## 📦 Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/yourusername/zeklavya-ai-tutor.git](https://github.com/yourusername/zeklavya-ai-tutor.git)
    cd zeklavya-ai-tutor
    ```

2.  **Install dependencies:**
    ```bash
    pip install streamlit openai
    ```

3.  **Run the application:**
    ```bash
    streamlit run app.py
    ```

## 🔑 Configuration

To use the AI features, you need an API Key from **OpenRouter** (or OpenAI/Google).
-   Enter your key in the sidebar when the app launches.
-   *Note: The code is set to use the free `nvidia/nemotron-3-nano-30b-a3b:free` model by default.*

## 📂 Project Structure

-   `app.py`: Main application logic containing the Agent classes and Streamlit UI.
-   `requirements.txt`: List of dependencies.

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.