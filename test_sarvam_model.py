#!/usr/bin/env python3
"""
Test script for Sarvam-1 model integration
This script tests the model loading and basic functionality
"""

import sys
import os

def test_model_import():
    """Test if required libraries are available"""
    try:
        from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
        import torch
        print("✅ All required libraries imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_model_loading():
    """Test Sarvam-1 model loading"""
    try:
        from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
        import torch
        
        model_name = "sarvamai/sarvam-1"
        print(f"🔄 Testing model loading: {model_name}")
        
        # Test tokenizer loading
        print("Loading tokenizer...")
        tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
        print("✅ Tokenizer loaded successfully")
        
        # Test model loading (this might take time and require significant memory)
        print("Loading model (this may take a while and require significant memory)...")
        model = AutoModelForCausalLM.from_pretrained(
            model_name,
            trust_remote_code=True,
            dtype=torch.float16,
            device_map="auto",
            low_cpu_mem_usage=True
        )
        print("✅ Model loaded successfully")
        
        # Test pipeline creation
        print("Creating text generation pipeline...")
        pipe = pipeline(
            "text-generation",
            model=model,
            tokenizer=tokenizer,
            max_length=256,
            temperature=0.7,
            do_sample=True,
            pad_token_id=tokenizer.eos_token_id
        )
        print("✅ Pipeline created successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Model loading error: {e}")
        print("💡 Note: This might be due to:")
        print("   - Insufficient memory (model requires significant RAM)")
        print("   - Network connectivity issues")
        print("   - Model availability on Hugging Face")
        return False

def test_basic_generation():
    """Test basic text generation"""
    try:
        from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
        import torch
        
        model_name = "sarvamai/sarvam-1"
        
        # Load components
        tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
        model = AutoModelForCausalLM.from_pretrained(
            model_name,
            trust_remote_code=True,
            dtype=torch.float16,
            device_map="auto",
            low_cpu_mem_usage=True
        )
        
        pipe = pipeline(
            "text-generation",
            model=model,
            tokenizer=tokenizer,
            max_length=256,
            temperature=0.7,
            do_sample=True,
            pad_token_id=tokenizer.eos_token_id
        )
        
        # Test with a simple Hindi prompt
        test_prompt = "यह हिंदी कहावत है: 'अति सर्वत्र वर्जयेत्'। इसका अर्थ है:"
        print(f"🔄 Testing generation with prompt: {test_prompt}")
        
        response = pipe(
            test_prompt, 
            max_new_tokens=50, 
            num_return_sequences=1,
            temperature=0.7,
            do_sample=True
        )
        
        generated_text = response[0]['generated_text'][len(test_prompt):].strip()
        print(f"✅ Generated response: {generated_text}")
        
        return True
        
    except Exception as e:
        print(f"❌ Generation test error: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Testing Sarvam-1 Model Integration")
    print("=" * 50)
    
    # Test 1: Import libraries
    if not test_model_import():
        print("\n❌ Library import test failed. Please install required packages:")
        print("pip install transformers torch")
        return False
    
    print()
    
    # Test 2: Model loading
    print("⚠️  Note: Model loading test requires significant memory and may take time")
    user_input = input("Do you want to proceed with model loading test? (y/n): ").lower()
    
    if user_input == 'y':
        if test_model_loading():
            print("\n✅ Model loading test passed!")
            
            # Test 3: Basic generation
            print("\n🔄 Testing basic text generation...")
            if test_basic_generation():
                print("\n✅ All tests passed! Sarvam-1 integration is working.")
            else:
                print("\n⚠️  Model loading passed but generation failed.")
        else:
            print("\n❌ Model loading test failed.")
            print("\n💡 This is normal if you don't have sufficient memory.")
            print("   The Streamlit app will handle this gracefully.")
    else:
        print("\n⏭️  Skipping model loading test.")
        print("✅ Library import test passed!")
    
    print("\n🎯 Next steps:")
    print("1. Run the Streamlit app: streamlit run app.py")
    print("2. Click 'Load Sarvam-1 Model' in the sidebar")
    print("3. Test proverb validation with different languages")
    
    return True

if __name__ == "__main__":
    main()
