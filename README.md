# 🎮 Prompt Playground

> **no cap, this is THE most interactive AI playground you'll ever use fr fr** 🔥

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Gemini](https://img.shields.io/badge/Google_Gemini-8E75B2?style=for-the-badge&logo=google&logoColor=white)

## 🤔 What's This About?

Ever wondered how AI personalities work? Or what happens when you crank up the temperature on an AI model? Well, you're in the right place bestie! 

This project lets you experiment with Google's Gemini AI in real-time. Adjust sliders, switch personalities, and watch the AI vibe shift instantly. It's giving **main character energy** ✨

## ✨ Features That Hit Different

- 🎭 **6 Unique AI Personalities** - From professional to straight-up unhinged
- 🌡️ **Temperature Control** - Make it serious or let it get creative
- 🎚️ **Token Sliders** - Control how much the AI yaps
- 💬 **Live Chat Interface** - Smooth convos with chat history
- 🎨 **Clean UI** - Built with Streamlit (it's bussin ngl)

## 🔥 Personalities We Got

| Personality | Vibe Check | What You Get |
|------------|------------|--------------|
| Friendly 😊 | Warm & supportive | Your AI bestie who's always hyping you up |
| Professional 💼 | Corporate szn | LinkedIn energy, perfect for work stuff |
| Gen-Z 😎 | Chronically online | Speaks fluent internet, understands the culture |
| Teacher 🧑‍🏫 | Patient educator | Breaks it down so your brain actually gets it |
| Motivational 🔥 | Hype beast mode | Will literally make you feel like you can do anything |
| Sarcastic 😏 | Chaotic energy | Witty comebacks and playful roasts (still nice tho) |

## 🚀 Quick Start (Let's Get This Bread)

### Prerequisites
- Python 3.8+ installed on your machine
- A Gemini API key (it's free, dw)
- Basic understanding of running Python scripts

### Installation

1. **Clone this repo** (duh)
```bash
git clone https://github.com/yourusername/prompt-playground.git
cd prompt-playground
```

2. **Install the dependencies**
```bash
pip install google-generativeai streamlit python-dotenv
```

3. **Get your Gemini API key**
   - Head to [Google AI Studio](https://aistudio.google.com/app/apikey)
   - Create a new API key
   - Copy that bad boy

4. **Create a `.env` file**
```bash
echo "GEMINI_API_KEY=your_api_key_here" > .env
```

5. **Run it!**
```bash
streamlit run app.py
```

Your browser should automatically open to `http://localhost:8501` 🎉

## 🎯 How to Use

1. Pick a personality from the sidebar (Gen-Z hits different fr)
2. Adjust the temperature slider
   - Low (0.1-0.5) = Focused, predictable
   - High (1.0-2.0) = Creative, sometimes unhinged
3. Set max tokens (how long you want responses)
4. Type your message and watch the magic happen ✨

## 🧪 Experiment Ideas

Try these for the full experience:

- Ask the **Gen-Z personality** to explain quantum physics (lowkey hilarious)
- Set **Sarcastic mode** + high temperature and ask dumb questions
- Use **Motivational** when you need that confidence boost
- **Professional** with low temp for actual work stuff
- Compare same prompt across all personalities (it's a whole vibe shift)

## 📁 Project Structure

```
prompt-playground/
│
├── app.py                 # Main Streamlit application
├── personalities.py       # AI personality definitions
├── .env                   # Your API key (DON'T COMMIT THIS)
├── .gitignore            # Keeps secrets safe
├── requirements.txt       # Python dependencies
└── README.md             # You are here 👋
```

## 🛠️ Tech Stack

- **Python** - The language of champions
- **Streamlit** - Makes pretty UIs without the pain
- **Google Gemini API** - The AI that powers everything
- **python-dotenv** - Keeps your secrets secret

## 🤝 Contributing

Found a bug? Got ideas? Wanna add more personalities?

1. Fork this repo
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

All contributions are welcome! Let's make this even better together 🤝

## 💡 Future Ideas (Coming Soon™)

- [ ] More AI models (Claude, GPT-4, etc.)
- [ ] Save favorite prompts
- [ ] Response comparison view
- [ ] Dark mode (for the night owls)
- [ ] Export chat history
- [ ] Custom personality creator
- [ ] Mobile-friendly UI

## ⚠️ Important Notes

- Don't commit your `.env` file (it's in `.gitignore` for a reason)
- Gemini API has rate limits on the free tier
- Be respectful with the API usage
- The Gen-Z personality might roast you (it's all love tho)

## 📝 License

MIT License - basically do whatever you want with this, just give credit where it's due 🤙

## 🙏 Acknowledgments

- Google for the Gemini API
- Streamlit for making web apps actually enjoyable
- The entire Gen-Z community for the slang dictionary
- Coffee ☕(lots of it)

## 📬 Connect With Me

Built with 💜 by **Shrisha**

- GitHub: [Shrisha1302 ](https://github.com/Shrisha1302)
- LinkedIn: [Shrisha S](linkedin.com/in/shrisha-s-535a4628b)
---

<div align="center">

### ⭐ Star this repo if it helped you!

**Made with vibes and Python** 🐍✨

*Remember: AI is a tool, not a replacement for your own creativity. Stay curious, keep learning!* 🚀

</div>