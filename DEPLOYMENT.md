# 🚀 Deployment Guide for Hugging Face Spaces

This guide will help you deploy the Indian Proverbs Collector app on Hugging Face Spaces.

## 📋 Prerequisites

1. **Hugging Face Account**: Create an account at [huggingface.co](https://huggingface.co)
2. **Git**: Ensure you have Git installed locally
3. **Hugging Face CLI** (optional but recommended): Install with `pip install huggingface_hub`

## 🛠️ Step-by-Step Deployment

### Step 1: Create a New Space

1. Go to [Hugging Face Spaces](https://huggingface.co/spaces)
2. Click **"Create new Space"**
3. Fill in the details:
   - **Space name**: `indian-proverbs-collector` (or your preferred name)
   - **License**: `MIT`
   - **SDK**: `Streamlit`
   - **Hardware**: `CPU basic` (free tier)
   - **Visibility**: `Public` (or Private if you prefer)

### Step 2: Upload Files

You can upload files in two ways:

#### Option A: Direct Upload (Web Interface)
1. In your Space, click **"Files and versions"**
2. Click **"Add file"** → **"Upload files"**
3. Upload these files:
   - `app.py` (main application)
   - `requirements.txt` (dependencies)
   - `packages.txt` (system packages)
   - `README.md` (documentation)
   - `sample_proverbs.json` (sample data)

#### Option B: Git Clone (Recommended)
1. Clone your Space repository:
   ```bash
   git clone https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME
   cd YOUR_SPACE_NAME
   ```

2. Copy all files from this project to the cloned directory
3. Commit and push:
   ```bash
   git add .
   git commit -m "Initial commit: Indian Proverbs Collector"
   git push
   ```

### Step 3: Configure Space Settings

1. Go to **"Settings"** tab in your Space
2. Update the following:
   - **Title**: `Indian Proverbs Collector`
   - **Subtitle**: `AI-powered collection of Indian proverbs using Sarvam AI models`
   - **Tags**: Add tags like `streamlit`, `indian-languages`, `proverbs`, `sarvam-ai`, `nlp`
   - **README**: The content will be automatically generated from your README.md

### Step 4: Hardware Configuration

For better performance with AI models:

1. Go to **"Settings"** → **"Hardware"**
2. Choose appropriate hardware:
   - **CPU basic**: Free tier, good for testing
   - **CPU upgrade**: Better performance for production
   - **GPU**: If you need faster model loading (paid)

### Step 5: Environment Variables (Optional)

If you need to set environment variables:

1. Go to **"Settings"** → **"Environment variables"**
2. Add variables like:
   - `HF_TOKEN`: Your Hugging Face token (if needed)
   - `MODEL_CACHE_DIR`: Model cache directory

## 🔧 Configuration Files Explained

### `requirements.txt`
Contains Python dependencies needed for the app:
- `streamlit`: Web framework
- `transformers`: Hugging Face transformers library
- `torch`: PyTorch for AI models
- Other supporting libraries

### `packages.txt`
Contains system-level packages:
- `libgl1-mesa-glx`: OpenGL libraries
- `libglib2.0-0`: GLib library

### `app.py`
Main Streamlit application with:
- Multi-language support
- AI model integration
- Data collection interface
- Export functionality

## 🚀 Launch Your App

1. After uploading files, your Space will automatically build
2. Monitor the build process in the **"Logs"** tab
3. Once built successfully, your app will be available at:
   `https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME`

## 🐛 Troubleshooting

### Common Issues

1. **Build Fails**
   - Check `requirements.txt` for correct package versions
   - Ensure all dependencies are compatible
   - Check logs for specific error messages

2. **Model Loading Issues**
   - Verify model names in `INDIAN_LANGUAGES` dictionary
   - Check if models are publicly available
   - Consider using smaller models for faster loading

3. **Memory Issues**
   - Upgrade to higher hardware tier
   - Implement model caching
   - Use lighter models

### Performance Optimization

1. **Model Caching**
   ```python
   @st.cache_resource
   def load_ai_model(language: str):
       # Model loading code
   ```

2. **Lazy Loading**
   - Load models only when needed
   - Implement model unloading

3. **Data Persistence**
   - Use Hugging Face datasets for data storage
   - Implement proper data caching

## 📊 Monitoring

1. **Usage Statistics**: Check Space analytics
2. **Error Logs**: Monitor logs for issues
3. **Performance**: Track response times and memory usage

## 🔄 Updates and Maintenance

1. **Code Updates**: Push changes to Git repository
2. **Dependency Updates**: Update `requirements.txt`
3. **Model Updates**: Update model names in configuration
4. **Documentation**: Keep README.md updated

## 🌟 Best Practices

1. **Error Handling**: Implement proper error handling
2. **User Experience**: Provide clear feedback to users
3. **Performance**: Optimize for Hugging Face Spaces constraints
4. **Security**: Don't expose sensitive information
5. **Documentation**: Keep documentation up-to-date

## 📞 Support

If you encounter issues:
1. Check Hugging Face Spaces documentation
2. Review error logs
3. Create issues in your repository
4. Contact Hugging Face support for platform issues

---

**Happy Deploying! 🎉**
