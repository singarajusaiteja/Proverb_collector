<<<<<<< HEAD
# Indain_proverbs_collector
# 📚 Indian Proverbs Collector

An open-source AI assistant for preserving Indian cultural heritage through intelligent proverb collection, validation, and translation. Built with Sarvam-1 AI model and designed for multilingual Indic language support.

## 🎯 Project Overview

**Indian Proverbs Collector** is a platform for collecting, validating, and preserving Indian proverbs across multiple languages. It leverages open-source AI technology to provide cultural context, automatic translation, and geographic mapping of traditional wisdom.

### 🌟 Key Features

- **AI-Powered Validation**: Uses Sarvam-1 model for proverb verification
- **Multilingual Support**: Indic language support with native scripts
- **Auto-Translation**: Intelligent translation between languages
- **Cultural Context**: Capture cultural significance and source
- **Geographic Mapping**: State, district, and village-level location tracking
- **Data Export**: CSV/JSON exports for research
- **Community Tools**: User feedback and collaboration features
- **Hugging Face Ready**: Optimized for deployment on HF Spaces

## 🚀 Quick Start

### Local Development

1. Clone the repository
   ```bash
   git clone <your-repo-url>
   cd indian-proverbs-collector
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application
   ```bash
   streamlit run app.py
   ```

4. Open your browser at `http://localhost:8501`

### Hugging Face Spaces Deployment

1. Create a new Space on Hugging Face (choose Streamlit)
2. Upload `app.py`, `requirements.txt`, and this `README.md`
3. Configure title, description and tags
4. The Space will build and deploy automatically

## 🛠️ Technical Details

### Supported Languages (examples)
- Hindi, Tamil, Telugu, Bengali, Gujarati, Marathi, Kannada, Malayalam, Punjabi, Odia

### AI Model
- Model: sarvamai/sarvam-1 (Indic language capabilities)

### Data Structure (example)
```json
{
  "id": 1,
  "proverb": "Original proverb text",
  "language": "Language name",
  "translation": "English translation",
  "context": "Cultural context",
  "source": "Source information",
  "timestamp": "ISO timestamp",
  "ai_validated": false
}
```

## 🔧 Configuration

Create a `.env` for local development:
```env
HF_TOKEN=your_huggingface_token
MODEL_CACHE_DIR=./models
```

## 🤝 Contributing

1. Fork the repo
2. Create a feature branch
3. Make changes and test
4. Submit a merge request

## 📄 License

This project is open source (AGPLv3).

---
If you want to keep the original GitLab starter template content, append it below or keep a copy in docs/README-template.md.
If you have run out of energy or time for your project, put a note at the top of the README saying that development has slowed down or stopped completely. Someone may choose to fork your project or volunteer to step in as a maintainer or owner, allowing your project to keep going. You can also make an explicit request for maintainers.
=======
# 📚 Sarvam Proverb Guide

An open-source AI assistant for preserving Indian cultural heritage through intelligent proverb collection, validation, and translation. Built with Sarvam-1 AI model and designed for multilingual Indic language support.

## 🎯 Project Overview

**Sarvam Proverb Guide** is a comprehensive platform for collecting, validating, and preserving Indian proverbs across multiple languages. It leverages open-source AI technology to provide cultural context, automatic translation, and geographic mapping of traditional wisdom.

### 🌟 Key Features

- **🤖 AI-Powered Validation**: Uses Sarvam-1 model for authentic proverb verification
- **🌐 Multilingual Support**: 11 Indian languages with native script support
- **🔄 Auto-Translation**: Intelligent translation between languages
- **🏛️ Cultural Context**: Comprehensive cultural significance capture
- **📍 Geographic Mapping**: State, district, and village-level location tracking
- **📊 Data Export**: Research-ready CSV/JSON export
- **👥 Community Features**: User feedback and collaboration tools
- **🚀 Hugging Face Ready**: Optimized for deployment on HF Spaces

## 🌟 Features

- **Multi-language Support**: Supports 10+ Indian languages including Hindi, Tamil, Telugu, Bengali, Gujarati, Marathi, Kannada, Malayalam, Punjabi, and Odia
- **AI-Powered Validation**: Uses Sarvam-1 model to validate and provide guidance on proverbs
- **Interactive Interface**: Beautiful, responsive UI with real-time statistics
- **Data Export**: Export collected proverbs in CSV or JSON format
- **Cultural Context**: Capture cultural background and meaning of proverbs
- **Hugging Face Ready**: Optimized for deployment on Hugging Face Spaces

## 🚀 Quick Start

### Local Development

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd indian-proverbs-collector
   ```

2. **Install dependencies**
   
   **Using uv (recommended):**
   ```bash
   uv sync
   ```
   
   **Using pip:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   
   **Using uv:**
   ```bash
   uv run streamlit run app.py
   ```
   
   **Using pip:**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser**
   Navigate to `http://localhost:8501`

### Hugging Face Spaces Deployment

1. **Create a new Space**
   - Go to [Hugging Face Spaces](https://huggingface.co/spaces)
   - Click "Create new Space"
   - Choose "Streamlit" as the SDK

2. **Upload files**
   - Upload `app.py`, `requirements.txt`, and this `README.md`
   - Set the title and description

3. **Configure Space**
   - Set the title: "Indian Proverbs Collector"
   - Set the description: "AI-powered Indian Proverbs Collection App"
   - Add tags: `streamlit`, `indian-languages`, `proverbs`, `sarvam-ai`, `nlp`

4. **Deploy**
   - The Space will automatically build and deploy
   - Access your app at `https://huggingface.co/spaces/your-username/your-space-name`

## 🛠️ Technical Details

### Supported Languages

| Language | Code | Script | Model |
|----------|------|--------|-------|
| Hindi | hi | Devanagari | sarvamai/sarvam-1 |
| Tamil | ta | Tamil | sarvamai/sarvam-1 |
| Telugu | te | Telugu | sarvamai/sarvam-1 |
| Bengali | bn | Bengali | sarvamai/sarvam-1 |
| Gujarati | gu | Gujarati | sarvamai/sarvam-1 |
| Marathi | mr | Devanagari | sarvamai/sarvam-1 |
| Kannada | kn | Kannada | sarvamai/sarvam-1 |
| Malayalam | ml | Malayalam | sarvamai/sarvam-1 |
| Punjabi | pa | Gurmukhi | sarvamai/sarvam-1 |
| Odia | or | Odia | sarvamai/sarvam-1 |

### AI Models

The application uses Sarvam AI's Sarvam-1 model, which is specifically designed for Indic languages:

- **Model**: sarvamai/sarvam-1
- **Languages**: Multiple Indian languages (Hindi, Tamil, Telugu, Bengali, etc.)
- **Capabilities**: Text generation, validation, cultural context analysis
- **Deployment**: Optimized for Hugging Face Spaces

### Data Structure

Each proverb entry contains:
```json
{
  "id": 1,
  "proverb": "Original proverb text",
  "language": "Language name",
  "translation": "English translation",
  "context": "Cultural context",
  "source": "Source information",
  "timestamp": "ISO timestamp",
  "ai_validated": false
}
```

## 📱 Usage Guide

### Adding Proverbs

1. **Select Language**: Choose your target Indian language from the sidebar
2. **Load AI Model**: Click "Load AI Model" to initialize the Sarvam AI model
3. **Enter Proverb**: Type the proverb in the selected language
4. **Add Context**: Optionally add translation, cultural context, and source
5. **Validate**: Use AI validation to get guidance on the proverb
6. **Submit**: Save the proverb to the collection

### AI Validation

The AI validation feature:
- Analyzes proverb authenticity
- Provides cultural context
- Offers usage guidance
- Gives confidence scores

### Data Management

- **View Statistics**: Real-time counts in the sidebar
- **Export Data**: Download as CSV or JSON
- **Clear Data**: Reset the collection (with confirmation)

## 🔧 Configuration

### Environment Variables

Create a `.env` file for local development:
```env
HF_TOKEN=your_huggingface_token
MODEL_CACHE_DIR=./models
```

### Customization

- **Add Languages**: Extend `INDIAN_LANGUAGES` dictionary
- **Modify UI**: Update CSS in the `st.markdown()` sections
- **Change Models**: Update model names in the configuration

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- **Sarvam AI** for providing excellent Indic language models
- **Hugging Face** for the platform and model hosting
- **Streamlit** for the amazing web framework
- **Indian Language Community** for preserving cultural heritage

## 📞 Support

For issues and questions:
- Create an issue on GitHub
- Contact: [your-email@example.com]

---

**Made with ❤️ for preserving Indian cultural heritage through technology**
>>>>>>> 9399037 (Initial commit)
