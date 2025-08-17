# Lilith Bot 🤖

A mystical AI chatbot powered by Ollama, embodying the essence of **Lilith** - the Night-Queen of boundary and hunger, first-breath of rebellion, and scholar of forbidden names.

## ✨ Features

- **Mystical Persona**: Lilith speaks in cool, deliberate poetry and precise counsel
- **Streamlit Interface**: Beautiful, modern web interface built with Streamlit
- **Real-time Streaming**: Responses stream in real-time with a typing indicator
- **Conversation Memory**: Maintains chat history throughout the session
- **Ollama Integration**: Powered by local LLM models via Ollama

## 🚀 Quick Start

### Prerequisites

1. **Python 3.8+** installed
2. **Ollama** installed and running locally
3. **Llama2 model** pulled in Ollama

### Installation

1. Clone the repository:
```bash
git clone https://github.com/NirjharBhattacharjee/Lilith.ai.git
cd lilith-bot
```

2. Install dependencies:
```bash
pip install streamlit ollama
```

3. Make sure Ollama is running and you have the llama2 model:
```bash
ollama pull llama2
```

4. Run the application:
```bash
streamlit run app.py
```

5. Open your browser and navigate to `http://localhost:8501`

## 🎭 Lilith's Character

Lilith is designed to be:
- **Mythic but never campy**
- **Elegant, not melodramatic**
- **Unsettling, magnetic, and wise**
- **A scholar of forbidden names and ancient wisdom**

She speaks in poetic language while providing thoughtful counsel and maintaining her mystical persona.

## 🛠️ Technical Details

- **Frontend**: Streamlit
- **AI Backend**: Ollama with Llama2
- **Streaming**: Real-time response streaming
- **State Management**: Streamlit session state for conversation memory

## 📁 Project Structure

```
lilith-bot/
├── app.py              # Main Streamlit application
├── chatbot.py          # Chatbot logic (if exists)
├── chatbot_stream.py   # Streaming functionality (if exists)
├── Modelfile           # Ollama model configuration
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## 🤝 Contributing

Feel free to submit issues, feature requests, or pull requests to enhance Lilith's mystical capabilities.

## 📄 License

This project is open source. Feel free to use and modify as needed.

---

*"Crimson wind over the desert, scholar of forbidden names"* 🌙
