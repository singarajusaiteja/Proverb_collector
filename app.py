import streamlit as st
import pandas as pd
import json
import os
from datetime import datetime
from typing import Dict
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
import torch

# Page configuration
st.set_page_config(
    page_title="Indian Proverbs Collector",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #FF6B6B;
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    .sub-header {
        font-size: 1.5rem;
        color: #4ECDC4;
        margin: 1rem 0;
    }
    .proverb-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        color: white;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
    }
    .language-selector {
        background: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Indian Languages Configuration
INDIAN_LANGUAGES = {
    "Hindi": {"code": "hi", "script": "Devanagari", "model": "sarvamai/sarvam-1"},
    "Tamil": {"code": "ta", "script": "Tamil", "model": "sarvamai/sarvam-1"},
    "Telugu": {"code": "te", "script": "Telugu", "model": "sarvamai/sarvam-1"},
    "Bengali": {"code": "bn", "script": "Bengali", "model": "sarvamai/sarvam-1"},
    "Gujarati": {"code": "gu", "script": "Gujarati", "model": "sarvamai/sarvam-1"},
    "Marathi": {"code": "mr", "script": "Devanagari", "model": "sarvamai/sarvam-1"},
    "Kannada": {"code": "kn", "script": "Kannada", "model": "sarvamai/sarvam-1"},
    "Malayalam": {"code": "ml", "script": "Malayalam", "model": "sarvamai/sarvam-1"},
    "Punjabi": {"code": "pa", "script": "Gurmukhi", "model": "sarvamai/sarvam-1"},
    "Odia": {"code": "or", "script": "Odia", "model": "sarvamai/sarvam-1"},
    "English": {"code": "en", "script": "Latin", "model": "sarvamai/sarvam-1"}
}

# Indian States and Districts
INDIAN_LOCATIONS = {
    "Andhra Pradesh": ["Anantapur", "Chittoor", "East Godavari", "Guntur", "Krishna", "Kurnool", "Nellore", "Prakasam", "Srikakulam", "Visakhapatnam", "Vizianagaram", "West Godavari", "YSR Kadapa"],
    "Arunachal Pradesh": ["Anjaw", "Changlang", "Dibang Valley", "East Kameng", "East Siang", "Kamle", "Kra Daadi", "Kurung Kumey", "Lepa Rada", "Lohit", "Longding", "Lower Dibang Valley", "Lower Siang", "Lower Subansiri", "Namsai", "Pakke Kessang", "Papum Pare", "Shi Yomi", "Siang", "Tawang", "Tirap", "Upper Siang", "Upper Subansiri", "West Kameng", "West Siang"],
    "Assam": ["Baksa", "Barpeta", "Biswanath", "Bongaigaon", "Cachar", "Charaideo", "Chirang", "Darrang", "Dhemaji", "Dhubri", "Dibrugarh", "Dima Hasao", "Goalpara", "Golaghat", "Hailakandi", "Hojai", "Jorhat", "Kamrup", "Kamrup Metropolitan", "Karbi Anglong", "Karimganj", "Kokrajhar", "Lakhimpur", "Majuli", "Morigaon", "Nagaon", "Nalbari", "Sivasagar", "Sonitpur", "South Salmara-Mankachar", "Tinsukia", "Udalguri", "West Karbi Anglong"],
    "Bihar": ["Araria", "Arwal", "Aurangabad", "Banka", "Begusarai", "Bhagalpur", "Bhojpur", "Buxar", "Darbhanga", "East Champaran", "Gaya", "Gopalganj", "Jamui", "Jehanabad", "Kaimur", "Katihar", "Khagaria", "Kishanganj", "Lakhisarai", "Madhepura", "Madhubani", "Munger", "Muzaffarpur", "Nalanda", "Nawada", "Patna", "Purnia", "Rohtas", "Saharsa", "Samastipur", "Saran", "Sheikhpura", "Sheohar", "Sitamarhi", "Siwan", "Supaul", "Vaishali", "West Champaran"],
    "Chhattisgarh": ["Balod", "Baloda Bazar", "Balrampur", "Bastar", "Bemetara", "Bijapur", "Bilaspur", "Dantewada", "Dhamtari", "Durg", "Gariaband", "Janjgir-Champa", "Jashpur", "Kabirdham", "Kanker", "Kondagaon", "Korba", "Koriya", "Mahasamund", "Mungeli", "Narayanpur", "Raigarh", "Raipur", "Rajnandgaon", "Sukma", "Surajpur", "Surguja"],
    "Goa": ["North Goa", "South Goa"],
    "Gujarat": ["Ahmedabad", "Amreli", "Anand", "Aravalli", "Banaskantha", "Bharuch", "Bhavnagar", "Botad", "Chhota Udaipur", "Dahod", "Dang", "Devbhoomi Dwarka", "Gandhinagar", "Gir Somnath", "Jamnagar", "Junagadh", "Kheda", "Kutch", "Mahisagar", "Mehsana", "Morbi", "Narmada", "Navsari", "Panchmahal", "Patan", "Porbandar", "Rajkot", "Sabarkantha", "Surat", "Surendranagar", "Tapi", "Vadodara", "Valsad"],
    "Haryana": ["Ambala", "Bhiwani", "Charkhi Dadri", "Faridabad", "Fatehabad", "Gurugram", "Hisar", "Jhajjar", "Jind", "Kaithal", "Karnal", "Kurukshetra", "Mahendragarh", "Nuh", "Palwal", "Panchkula", "Panipat", "Rewari", "Rohtak", "Sirsa", "Sonipat", "Yamunanagar"],
    "Himachal Pradesh": ["Bilaspur", "Chamba", "Hamirpur", "Kangra", "Kinnaur", "Kullu", "Lahaul and Spiti", "Mandi", "Shimla", "Sirmaur", "Solan", "Una"],
    "Jharkhand": ["Bokaro", "Chatra", "Deoghar", "Dhanbad", "Dumka", "East Singhbhum", "Garhwa", "Giridih", "Godda", "Gumla", "Hazaribagh", "Jamtara", "Khunti", "Koderma", "Latehar", "Lohardaga", "Pakur", "Palamu", "Ramgarh", "Ranchi", "Sahibganj", "Seraikela Kharsawan", "Simdega", "West Singhbhum"],
    "Karnataka": ["Bagalkot", "Ballari", "Belagavi", "Bengaluru Rural", "Bengaluru Urban", "Bidar", "Chamarajanagar", "Chikballapur", "Chikkamagaluru", "Chitradurga", "Dakshina Kannada", "Davangere", "Dharwad", "Gadag", "Hassan", "Haveri", "Kalaburagi", "Kodagu", "Kolar", "Koppal", "Mandya", "Mysuru", "Raichur", "Ramanagara", "Shivamogga", "Tumakuru", "Udupi", "Uttara Kannada", "Vijayapura", "Yadgir"],
    "Kerala": ["Alappuzha", "Ernakulam", "Idukki", "Kannur", "Kasaragod", "Kollam", "Kottayam", "Kozhikode", "Malappuram", "Palakkad", "Pathanamthitta", "Thiruvananthapuram", "Thrissur", "Wayanad"],
    "Madhya Pradesh": ["Agar Malwa", "Alirajpur", "Anuppur", "Ashoknagar", "Balaghat", "Barwani", "Betul", "Bhind", "Bhopal", "Burhanpur", "Chhatarpur", "Chhindwara", "Damoh", "Datia", "Dewas", "Dhar", "Dindori", "Guna", "Gwalior", "Harda", "Hoshangabad", "Indore", "Jabalpur", "Jhabua", "Katni", "Khandwa", "Khargone", "Mandla", "Mandsaur", "Morena", "Narsinghpur", "Neemuch", "Panna", "Raisen", "Rajgarh", "Ratlam", "Rewa", "Sagar", "Satna", "Sehore", "Seoni", "Shahdol", "Shajapur", "Sheopur", "Shivpuri", "Sidhi", "Singrauli", "Tikamgarh", "Ujjain", "Umaria", "Vidisha"],
    "Maharashtra": ["Ahmednagar", "Akola", "Amravati", "Aurangabad", "Beed", "Bhandara", "Buldhana", "Chandrapur", "Dhule", "Gadchiroli", "Gondia", "Hingoli", "Jalgaon", "Jalna", "Kolhapur", "Latur", "Mumbai City", "Mumbai Suburban", "Nagpur", "Nanded", "Nandurbar", "Nashik", "Osmanabad", "Palghar", "Parbhani", "Pune", "Raigad", "Ratnagiri", "Sangli", "Satara", "Sindhudurg", "Solapur", "Thane", "Wardha", "Washim", "Yavatmal"],
    "Manipur": ["Bishnupur", "Chandel", "Churachandpur", "Imphal East", "Imphal West", "Jiribam", "Kakching", "Kamjong", "Kangpokpi", "Noney", "Pherzawl", "Senapati", "Tamenglong", "Tengnoupal", "Thoubal", "Ukhrul"],
    "Meghalaya": ["East Garo Hills", "East Jaintia Hills", "East Khasi Hills", "North Garo Hills", "Ri Bhoi", "South Garo Hills", "South West Garo Hills", "South West Khasi Hills", "West Garo Hills", "West Jaintia Hills", "West Khasi Hills"],
    "Mizoram": ["Aizawl", "Champhai", "Hnahthial", "Khawzawl", "Kolasib", "Lawngtlai", "Lunglei", "Mamit", "Saiha", "Saitual", "Serchhip"],
    "Nagaland": ["Dimapur", "Kiphire", "Kohima", "Longleng", "Mokokchung", "Mon", "Peren", "Phek", "Tuensang", "Wokha", "Zunheboto"],
    "Odisha": ["Angul", "Balangir", "Balasore", "Bargarh", "Bhadrak", "Boudh", "Cuttack", "Deogarh", "Dhenkanal", "Gajapati", "Ganjam", "Jagatsinghpur", "Jajpur", "Jharsuguda", "Kalahandi", "Kandhamal", "Kendrapara", "Kendujhar", "Khordha", "Koraput", "Malkangiri", "Mayurbhanj", "Nabarangpur", "Nayagarh", "Nuapada", "Puri", "Rayagada", "Sambalpur", "Subarnapur", "Sundargarh"],
    "Punjab": ["Amritsar", "Barnala", "Bathinda", "Faridkot", "Fatehgarh Sahib", "Fazilka", "Ferozepur", "Gurdaspur", "Hoshiarpur", "Jalandhar", "Kapurthala", "Ludhiana", "Mansa", "Moga", "Muktsar", "Pathankot", "Patiala", "Rupnagar", "Sahibzada Ajit Singh Nagar", "Sangrur", "Shahid Bhagat Singh Nagar", "Tarn Taran"],
    "Rajasthan": ["Ajmer", "Alwar", "Banswara", "Baran", "Barmer", "Bharatpur", "Bhilwara", "Bikaner", "Bundi", "Chittorgarh", "Churu", "Dausa", "Dholpur", "Dungarpur", "Hanumangarh", "Jaipur", "Jaisalmer", "Jalore", "Jhalawar", "Jhunjhunu", "Jodhpur", "Karauli", "Kota", "Nagaur", "Pali", "Pratapgarh", "Rajsamand", "Sawai Madhopur", "Sikar", "Sirohi", "Sri Ganganagar", "Tonk", "Udaipur"],
    "Sikkim": ["East Sikkim", "North Sikkim", "South Sikkim", "West Sikkim"],
    "Tamil Nadu": ["Ariyalur", "Chengalpattu", "Chennai", "Coimbatore", "Cuddalore", "Dharmapuri", "Dindigul", "Erode", "Kallakurichi", "Kanchipuram", "Karur", "Krishnagiri", "Madurai", "Mayiladuthurai", "Nagapattinam", "Namakkal", "Nilgiris", "Perambalur", "Pudukkottai", "Ramanathapuram", "Ranipet", "Salem", "Sivaganga", "Tenkasi", "Thanjavur", "Theni", "Thoothukudi", "Tiruchirappalli", "Tirunelveli", "Tirupathur", "Tiruppur", "Tiruvallur", "Tiruvannamalai", "Tiruvarur", "Vellore", "Viluppuram", "Virudhunagar"],
    "Telangana": ["Adilabad", "Bhadradri Kothagudem", "Hyderabad", "Jagtial", "Jangaon", "Jayashankar Bhupalpally", "Jogulamba Gadwal", "Kamareddy", "Karimnagar", "Khammam", "Komaram Bheem Asifabad", "Mahabubabad", "Mahabubnagar", "Mancherial", "Medak", "Medchal-Malkajgiri", "Mulugu", "Nagarkurnool", "Nalgonda", "Narayanpet", "Nirmal", "Nizamabad", "Peddapalli", "Rajanna Sircilla", "Rangareddy", "Sangareddy", "Siddipet", "Suryapet", "Vikarabad", "Wanaparthy", "Warangal Rural", "Warangal Urban", "Yadadri Bhuvanagiri"],
    "Tripura": ["Dhalai", "Gomati", "Khowai", "North Tripura", "Sepahijala", "South Tripura", "Unakoti", "West Tripura"],
    "Uttar Pradesh": ["Agra", "Aligarh", "Allahabad", "Ambedkar Nagar", "Amethi", "Amroha", "Auraiya", "Ayodhya", "Azamgarh", "Baghpat", "Bahraich", "Ballia", "Balrampur", "Banda", "Barabanki", "Bareilly", "Basti", "Bhadohi", "Bijnor", "Budaun", "Bulandshahr", "Chandauli", "Chitrakoot", "Deoria", "Etah", "Etawah", "Farrukhabad", "Fatehpur", "Firozabad", "Gautam Buddha Nagar", "Ghaziabad", "Ghazipur", "Gonda", "Gorakhpur", "Hamirpur", "Hapur", "Hardoi", "Hathras", "Jalaun", "Jaunpur", "Jhansi", "Kannauj", "Kanpur Dehat", "Kanpur Nagar", "Kasganj", "Kaushambi", "Kheri", "Kushinagar", "Lalitpur", "Lucknow", "Maharajganj", "Mahoba", "Mainpuri", "Mathura", "Mau", "Meerut", "Mirzapur", "Moradabad", "Muzaffarnagar", "Pilibhit", "Pratapgarh", "Prayagraj", "Raebareli", "Rampur", "Saharanpur", "Sambhal", "Sant Kabir Nagar", "Shahjahanpur", "Shamli", "Shravasti", "Siddharthnagar", "Sitapur", "Sonbhadra", "Sultanpur", "Unnao", "Varanasi"],
    "Uttarakhand": ["Almora", "Bageshwar", "Chamoli", "Champawat", "Dehradun", "Haridwar", "Nainital", "Pauri Garhwal", "Pithoragarh", "Rudraprayag", "Tehri Garhwal", "Udham Singh Nagar", "Uttarkashi"],
    "West Bengal": ["Alipurduar", "Bankura", "Birbhum", "Cooch Behar", "Dakshin Dinajpur", "Darjeeling", "Hooghly", "Howrah", "Jalpaiguri", "Jhargram", "Kalimpong", "Kolkata", "Malda", "Murshidabad", "Nadia", "North 24 Parganas", "Paschim Bardhaman", "Paschim Medinipur", "Purba Bardhaman", "Purba Medinipur", "Purulia", "South 24 Parganas", "Uttar Dinajpur"]
}

# Initialize session state
if 'proverbs_data' not in st.session_state:
    st.session_state.proverbs_data = []
if 'selected_language' not in st.session_state:
    st.session_state.selected_language = "Hindi"
if 'ai_model' not in st.session_state:
    st.session_state.ai_model = None
if 'tokenizer' not in st.session_state:
    st.session_state.tokenizer = None

@st.cache_resource
def load_ai_model(language: str):
    """Load the Sarvam-1 AI model for Indic language processing"""
    try:
        model_name = "sarvamai/sarvam-1"
        st.info(f"Loading Sarvam-1 model for {language}: {model_name}")
        
        # Check if accelerate is available
        try:
            import accelerate  # noqa: F401
            use_device_map = True
        except ImportError:
            st.warning("⚠️ Accelerate not available. Installing...")
            import subprocess
            import sys
            subprocess.check_call([sys.executable, "-m", "pip", "install", "accelerate"])
            import accelerate  # noqa: F401
            use_device_map = True
        
        # Load tokenizer and model
        tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
        
        # Try with device_map first, fallback to CPU if needed
        try:
            model = AutoModelForCausalLM.from_pretrained(
                model_name,
                trust_remote_code=True,
                dtype=torch.float16,
                device_map="auto" if use_device_map else None,
                low_cpu_mem_usage=True
            )
        except Exception as device_error:
            st.warning(f"⚠️ Device mapping failed: {device_error}")
            st.info("🔄 Falling back to CPU loading...")
            model = AutoModelForCausalLM.from_pretrained(
                model_name,
                trust_remote_code=True,
                torch_dtype=torch.float16,
                low_cpu_mem_usage=True
            )
        
        # Create text generation pipeline
        pipe = pipeline(
            "text-generation",
            model=model,
            tokenizer=tokenizer,
            max_length=256,
            temperature=0.7,
            do_sample=True,
            pad_token_id=tokenizer.eos_token_id
        )
        
        return pipe, tokenizer
    except Exception as e:
        st.error(f"Error loading Sarvam-1 model: {str(e)}")
        st.info("💡 Try installing accelerate: pip install accelerate")
        return None, None

def translate_text(text: str, source_lang: str, target_lang: str, ai_pipeline) -> str:
    """Translate text from source language to target language using Sarvam-1"""
    if not ai_pipeline or source_lang == target_lang:
        return text
    
    try:
        # Create translation prompt
        source_lang_name = source_lang
        target_lang_name = target_lang
        
        prompt = f"Translate this {source_lang_name} text to {target_lang_name}: '{text}'"
        
        response = ai_pipeline(
            prompt,
            max_new_tokens=100,
            num_return_sequences=1,
            temperature=0.3,
            do_sample=True
        )
        
        translated_text = response[0]['generated_text'][len(prompt):].strip()
        
        # Clean up the response
        if not translated_text or len(translated_text) < 5:
            return text
        
        return translated_text
        
    except Exception as e:
        st.warning(f"Translation failed: {str(e)}")
        return text

def validate_proverb(proverb: str, language: str, ai_pipeline) -> Dict:
    """Use Sarvam-1 AI to validate and provide guidance on the proverb"""
    if not ai_pipeline:
        return {"valid": True, "guidance": "AI model not available for validation"}
    
    try:
        # Create a prompt for proverb validation in the target language
        language_codes = {
            "Hindi": "हिंदी", "Tamil": "தமிழ்", "Telugu": "తెలుగు", 
            "Bengali": "বাংলা", "Gujarati": "ગુજરાતી", "Marathi": "मराठी",
            "Kannada": "ಕನ್ನಡ", "Malayalam": "മലയാളം", "Punjabi": "ਪੰਜਾਬੀ", "Odia": "ଓଡ଼ିଆ"
        }
        
        lang_name = language_codes.get(language, language)
        
        # Create a more specific prompt for Sarvam-1
        prompt = f"यह {lang_name} कहावत है: '{proverb}'. इसका अर्थ और सांस्कृतिक संदर्भ बताइए।"
        
        # Generate response
        response = ai_pipeline(
            prompt, 
            max_new_tokens=150, 
            num_return_sequences=1,
            temperature=0.7,
            do_sample=True
        )
        
        ai_guidance = response[0]['generated_text'][len(prompt):].strip()
        
        # Clean up the response
        if not ai_guidance or len(ai_guidance) < 10:
            ai_guidance = f"यह {lang_name} कहावत सांस्कृतिक रूप से महत्वपूर्ण है।"
        
        return {
            "valid": True,
            "guidance": ai_guidance,
            "confidence": 0.8
        }
    except Exception as e:
        return {
            "valid": True,
            "guidance": f"AI validation failed: {str(e)}",
            "confidence": 0.5
        }

def save_proverb_data(proverb_data: Dict):
    """Save proverb data to session state and local file"""
    st.session_state.proverbs_data.append(proverb_data)
    
    # Save to local JSON file
    data_file = "proverbs_collection.json"
    try:
        if os.path.exists(data_file):
            with open(data_file, 'r', encoding='utf-8') as f:
                existing_data = json.load(f)
        else:
            existing_data = []
        
        existing_data.append(proverb_data)
        
        with open(data_file, 'w', encoding='utf-8') as f:
            json.dump(existing_data, f, ensure_ascii=False, indent=2)
            
    except Exception as e:
        st.error(f"Error saving data: {str(e)}")

def main():
    # Main header
    st.markdown('<h1 class="main-header">📚 Indian Proverbs Collector</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; font-size: 1.2rem; color: #666;">AI-Powered Collection and Validation of Indian Proverbs</p>', unsafe_allow_html=True)
    
    # Sidebar for language selection and statistics
    with st.sidebar:
        st.markdown('<h2 class="sub-header">🌐 Language Selection</h2>', unsafe_allow_html=True)
        
        selected_language = st.selectbox(
            "Choose Indian Language:",
            options=list(INDIAN_LANGUAGES.keys()),
            index=list(INDIAN_LANGUAGES.keys()).index(st.session_state.selected_language)
        )
        
        if selected_language != st.session_state.selected_language:
            st.session_state.selected_language = selected_language
            st.session_state.ai_model = None
            st.session_state.tokenizer = None
            st.rerun()
        
        language_info = INDIAN_LANGUAGES[selected_language]
        st.info(f"""
        **Language:** {selected_language}  
        **Script:** {language_info['script']}  
        **Code:** {language_info['code']}  
        **AI Model:** Sarvam-1
        """)
        
        # Load AI model button
        if st.button("🤖 Load Sarvam-1 Model", type="primary"):
            with st.spinner(f"Loading Sarvam-1 model for {selected_language}..."):
                ai_model, tokenizer = load_ai_model(selected_language)
                if ai_model:
                    st.session_state.ai_model = ai_model
                    st.session_state.tokenizer = tokenizer
                    st.success("✅ Sarvam-1 model loaded successfully!")
                else:
                    st.error("❌ Failed to load Sarvam-1 model")
        
        # Statistics
        st.markdown('<h3 class="sub-header">📊 Statistics</h3>', unsafe_allow_html=True)
        total_proverbs = len(st.session_state.proverbs_data)
        
        # Count proverbs by target language (handle both old and new formats)
        language_proverbs = len([
            p for p in st.session_state.proverbs_data 
            if p.get('target_language', p.get('language', '')) == selected_language
        ])
        
        # Count unique input languages
        input_languages = set()
        for p in st.session_state.proverbs_data:
            if p.get('input_language'):
                input_languages.add(p['input_language'])
            elif p.get('language'):
                input_languages.add(p['language'])
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Proverbs", total_proverbs)
        with col2:
            st.metric(f"{selected_language} Proverbs", language_proverbs)
        with col3:
            st.metric("Languages Used", len(input_languages))
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown('<h2 class="sub-header">✍️ Add New Proverb</h2>', unsafe_allow_html=True)
        
        # Proverb input form
        with st.form("proverb_form"):
            # Input language selection
            input_language = st.selectbox(
                "Choose your input language:",
                options=list(INDIAN_LANGUAGES.keys()),
                help="Select the language you want to type in"
            )
            
            proverb_text = st.text_area(
                f"Enter Proverb in {input_language}:",
                height=100,
                placeholder=f"Type your proverb in {input_language} here..."
            )
            
            # Translation section
            st.markdown("**Translation:**")
            col_trans1, col_trans2 = st.columns([1, 1])
            with col_trans1:
                translation = st.text_input(
                    f"Translation to {selected_language}:",
                    placeholder=f"Translation in {selected_language}",
                    help="Will be auto-translated if left empty"
                )
            with col_trans2:
                english_translation = st.text_input(
                    "English Translation:",
                    placeholder="English translation",
                    help="Will be auto-translated if left empty"
                )
            
            # Cultural significance
            cultural_significance = st.text_area(
                "Cultural Significance:",
                height=80,
                placeholder="Explain the cultural importance, traditional usage, festivals, ceremonies, or social contexts..."
            )
            
            # Location information
            st.markdown("**Location Information:**")
            col_loc1, col_loc2, col_loc3 = st.columns([1, 1, 1])
            with col_loc1:
                state = st.selectbox(
                    "State:",
                    options=[""] + list(INDIAN_LOCATIONS.keys()),
                    help="Select the state where this proverb is commonly used"
                )
            with col_loc2:
                district = st.selectbox(
                    "District:",
                    options=[""] + (INDIAN_LOCATIONS.get(state, []) if state else []),
                    help="Select the district",
                    disabled=not state
                )
            with col_loc3:
                village = st.text_input(
                    "Village/Town (Optional):",
                    placeholder="Enter village or town name"
                )
            
            # Additional context
            context = st.text_area(
                "Additional Context (Optional):",
                height=60,
                placeholder="Any other relevant information..."
            )
            
            source = st.text_input(
                "Source (Optional):",
                placeholder="Where did you hear/learn this proverb?"
            )
            
            col_submit1, col_submit2 = st.columns([1, 1])
            with col_submit1:
                submit_proverb = st.form_submit_button("📝 Submit Proverb", type="primary")
            with col_submit2:
                validate_proverb_btn = st.form_submit_button("🤖 Sarvam-1 Validate")
        
        # Handle form submission
        if submit_proverb and proverb_text.strip():
            # Auto-translate if translations are empty and AI model is available
            final_translation = translation.strip() if translation else ""
            final_english_translation = english_translation.strip() if english_translation else ""
            
            if st.session_state.ai_model:
                if not final_translation and input_language != selected_language:
                    with st.spinner("🔄 Auto-translating to target language..."):
                        final_translation = translate_text(
                            proverb_text.strip(), 
                            input_language, 
                            selected_language, 
                            st.session_state.ai_model
                        )
                
                if not final_english_translation and input_language != "English":
                    with st.spinner("🔄 Auto-translating to English..."):
                        final_english_translation = translate_text(
                            proverb_text.strip(), 
                            input_language, 
                            "English", 
                            st.session_state.ai_model
                        )
            
            proverb_data = {
                "id": len(st.session_state.proverbs_data) + 1,
                "proverb": proverb_text.strip(),
                "input_language": input_language,
                "target_language": selected_language,
                "translation": final_translation,
                "english_translation": final_english_translation,
                "cultural_significance": cultural_significance.strip() if cultural_significance else "",
                "location": {
                    "state": state if state else "",
                    "district": district if district else "",
                    "village": village.strip() if village else ""
                },
                "context": context.strip() if context else "",
                "source": source.strip() if source else "",
                "timestamp": datetime.now().isoformat(),
                "ai_validated": False
            }
            
            save_proverb_data(proverb_data)
            st.success("✅ Proverb added successfully!")
            st.rerun()
        
        elif validate_proverb_btn and proverb_text.strip():
            if st.session_state.ai_model:
                with st.spinner("🤖 Sarvam-1 is analyzing your proverb..."):
                    validation_result = validate_proverb(
                        proverb_text.strip(), 
                        selected_language, 
                        st.session_state.ai_model
                    )
                
                st.markdown('<div class="proverb-card">', unsafe_allow_html=True)
                st.markdown("### 🤖 Sarvam-1 Validation Results")
                st.markdown(f"**Guidance:** {validation_result['guidance']}")
                st.markdown(f"**Confidence:** {validation_result['confidence']:.2f}")
                st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.warning("⚠️ Please load the Sarvam-1 model first to validate proverbs.")
    
    with col2:
        st.markdown('<h2 class="sub-header">📋 Recent Proverbs</h2>', unsafe_allow_html=True)
        
        # Display recent proverbs
        recent_proverbs = st.session_state.proverbs_data[-5:] if st.session_state.proverbs_data else []
        
        if recent_proverbs:
            for proverb in reversed(recent_proverbs):
                # Handle both old and new data formats
                proverb_lang = proverb.get('target_language', proverb.get('language', 'Unknown'))
                proverb_id = proverb.get('id', 'N/A')
                
                with st.expander(f"Proverb #{proverb_id} - {proverb_lang}"):
                    st.write(f"**Proverb:** {proverb['proverb']}")
                    
                    # Show input language if different from target
                    if proverb.get('input_language') and proverb.get('input_language') != proverb_lang:
                        st.write(f"**Input Language:** {proverb['input_language']}")
                    
                    # Show translations
                    if proverb.get('translation'):
                        st.write(f"**Translation:** {proverb['translation']}")
                    if proverb.get('english_translation'):
                        st.write(f"**English:** {proverb['english_translation']}")
                    
                    # Show cultural significance
                    if proverb.get('cultural_significance'):
                        st.write(f"**Cultural Significance:** {proverb['cultural_significance']}")
                    
                    # Show location
                    location = proverb.get('location', {})
                    if location.get('state') or location.get('district') or location.get('village'):
                        location_parts = []
                        if location.get('village'):
                            location_parts.append(location['village'])
                        if location.get('district'):
                            location_parts.append(location['district'])
                        if location.get('state'):
                            location_parts.append(location['state'])
                        st.write(f"**Location:** {', '.join(location_parts)}")
                    
                    # Show additional context
                    if proverb.get('context'):
                        st.write(f"**Context:** {proverb['context']}")
                    
                    st.write(f"**Added:** {proverb['timestamp'][:19]}")
        else:
            st.info("No proverbs added yet. Start by adding your first proverb!")
    
    # User feedback section
    st.markdown("---")
    st.markdown('<h2 class="sub-header">📝 User Feedback</h2>', unsafe_allow_html=True)
    
    with st.expander("Share Your Experience", expanded=False):
        st.markdown("Help us improve the Sarvam Proverb Guide!")
        
        # Quick feedback form
        col_fb1, col_fb2 = st.columns([2, 1])
        with col_fb1:
            user_rating = st.slider("Rate your experience", 1, 5, 3, help="1 = Poor, 5 = Excellent")
            user_comments = st.text_area("Comments (Optional)", placeholder="What did you like? Any suggestions?")
        with col_fb2:
            if st.button("Submit Quick Feedback", type="secondary"):
                # Simple feedback collection
                feedback_data = {
                    "timestamp": datetime.now().isoformat(),
                    "rating": user_rating,
                    "comments": user_comments,
                    "language_used": selected_language,
                    "session_id": st.session_state.get('session_id', 'unknown')
                }
                
                # Save to feedback file
                feedback_file = "quick_feedback.json"
                try:
                    if os.path.exists(feedback_file):
                        with open(feedback_file, 'r', encoding='utf-8') as f:
                            existing_feedback = json.load(f)
                    else:
                        existing_feedback = []
                    
                    existing_feedback.append(feedback_data)
                    
                    with open(feedback_file, 'w', encoding='utf-8') as f:
                        json.dump(existing_feedback, f, ensure_ascii=False, indent=2)
                    
                    st.success("✅ Thank you for your feedback!")
                except Exception as e:
                    st.error(f"Error saving feedback: {str(e)}")
        
        st.markdown("For detailed feedback, visit our [Feedback System](user_feedback_system.py)")
    
    # Data export section
    st.markdown("---")
    st.markdown('<h2 class="sub-header">📤 Export Data</h2>', unsafe_allow_html=True)
    
    col_export1, col_export2, col_export3 = st.columns(3)
    
    with col_export1:
        if st.button("📊 Export as CSV"):
            if st.session_state.proverbs_data:
                df = pd.DataFrame(st.session_state.proverbs_data)
                csv = df.to_csv(index=False)
                st.download_button(
                    label="Download CSV",
                    data=csv,
                    file_name=f"indian_proverbs_{datetime.now().strftime('%Y%m%d')}.csv",
                    mime="text/csv"
                )
            else:
                st.warning("No data to export")
    
    with col_export2:
        if st.button("📄 Export as JSON"):
            if st.session_state.proverbs_data:
                json_data = json.dumps(st.session_state.proverbs_data, ensure_ascii=False, indent=2)
                st.download_button(
                    label="Download JSON",
                    data=json_data,
                    file_name=f"indian_proverbs_{datetime.now().strftime('%Y%m%d')}.json",
                    mime="application/json"
                )
            else:
                st.warning("No data to export")
    
    with col_export3:
        if st.button("🗑️ Clear All Data"):
            if st.button("Confirm Clear", type="secondary"):
                st.session_state.proverbs_data = []
                if os.path.exists("proverbs_collection.json"):
                    os.remove("proverbs_collection.json")
                st.success("All data cleared!")
                st.rerun()

if __name__ == "__main__":
    main()
