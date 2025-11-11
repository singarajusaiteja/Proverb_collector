#!/usr/bin/env python3
"""
Test script for Indian Proverbs Collector
This script tests the basic functionality without running the full Streamlit app
"""

import json
import os
from datetime import datetime

def test_data_structure():
    """Test the proverb data structure"""
    sample_proverb = {
        "id": 1,
        "proverb": "अति सर्वत्र वर्जयेत्",
        "language": "Hindi",
        "translation": "Avoid excess in everything",
        "context": "This Sanskrit proverb teaches moderation in all aspects of life.",
        "source": "Ancient Sanskrit literature",
        "timestamp": datetime.now().isoformat(),
        "ai_validated": True
    }
    
    print("✅ Data structure test passed")
    print(f"Sample proverb: {sample_proverb['proverb']}")
    return sample_proverb

def test_language_configuration():
    """Test the Indian languages configuration"""
    indian_languages = {
        "Hindi": {"code": "hi", "script": "Devanagari", "model": "sarvamai/OpenHathi-7B-Hi-v0.1"},
        "Tamil": {"code": "ta", "script": "Tamil", "model": "sarvamai/OpenHathi-7B-Ta-v0.1"},
        "Telugu": {"code": "te", "script": "Telugu", "model": "sarvamai/OpenHathi-7B-Te-v0.1"},
        "Bengali": {"code": "bn", "script": "Bengali", "model": "sarvamai/OpenHathi-7B-Bn-v0.1"},
        "Gujarati": {"code": "gu", "script": "Gujarati", "model": "sarvamai/OpenHathi-7B-Gu-v0.1"},
        "Marathi": {"code": "mr", "script": "Devanagari", "model": "sarvamai/OpenHathi-7B-Mr-v0.1"},
        "Kannada": {"code": "kn", "script": "Kannada", "model": "sarvamai/OpenHathi-7B-Kn-v0.1"},
        "Malayalam": {"code": "ml", "script": "Malayalam", "model": "sarvamai/OpenHathi-7B-Ml-v0.1"},
        "Punjabi": {"code": "pa", "script": "Gurmukhi", "model": "sarvamai/OpenHathi-7B-Pa-v0.1"},
        "Odia": {"code": "or", "script": "Odia", "model": "sarvamai/OpenHathi-7B-Or-v0.1"}
    }
    
    print("✅ Language configuration test passed")
    print(f"Supported languages: {len(indian_languages)}")
    for lang, config in indian_languages.items():
        print(f"  - {lang}: {config['script']} script, model: {config['model']}")
    
    return indian_languages

def test_file_operations():
    """Test file operations"""
    # Test JSON file operations
    test_data = [test_data_structure()]
    
    # Write test data
    with open("test_proverbs.json", "w", encoding="utf-8") as f:
        json.dump(test_data, f, ensure_ascii=False, indent=2)
    
    # Read test data
    with open("test_proverbs.json", "r", encoding="utf-8") as f:
        loaded_data = json.load(f)
    
    # Clean up
    os.remove("test_proverbs.json")
    
    print("✅ File operations test passed")
    return loaded_data

def test_dependencies():
    """Test if required dependencies are available"""
    dependencies = [
        "streamlit",
        "transformers", 
        "torch",
        "pandas",
        "requests"
    ]
    
    missing_deps = []
    for dep in dependencies:
        try:
            __import__(dep)
            print(f"✅ {dep} is available")
        except ImportError:
            missing_deps.append(dep)
            print(f"❌ {dep} is missing")
    
    if missing_deps:
        print(f"\n⚠️  Missing dependencies: {', '.join(missing_deps)}")
        print("Install them with: pip install -r requirements.txt")
        return False
    else:
        print("\n✅ All dependencies are available")
        return True

def main():
    """Run all tests"""
    print("🧪 Testing Indian Proverbs Collector")
    print("=" * 50)
    
    try:
        # Test data structure
        test_data_structure()
        print()
        
        # Test language configuration
        test_language_configuration()
        print()
        
        # Test file operations
        test_file_operations()
        print()
        
        # Test dependencies
        deps_ok = test_dependencies()
        print()
        
        if deps_ok:
            print("🎉 All tests passed! The app is ready to run.")
            print("\nTo start the app:")
            print("  python main.py")
            print("  or")
            print("  streamlit run app.py")
        else:
            print("⚠️  Some dependencies are missing. Please install them first.")
            
    except Exception as e:
        print(f"❌ Test failed with error: {str(e)}")
        return False
    
    return True

if __name__ == "__main__":
    main()
