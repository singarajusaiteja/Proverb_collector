#!/usr/bin/env python3
"""
User Feedback Collection System for Sarvam Proverb Guide
Implements structured feedback collection and analysis
"""

import streamlit as st
import json
import pandas as pd
from datetime import datetime
from typing import Dict, List
import os

class FeedbackCollector:
    """Collects and manages user feedback for the proverb collection system"""
    
    def __init__(self):
        self.feedback_file = "user_feedback.json"
        self.load_feedback_data()
    
    def load_feedback_data(self):
        """Load existing feedback data"""
        if os.path.exists(self.feedback_file):
            with open(self.feedback_file, 'r', encoding='utf-8') as f:
                self.feedback_data = json.load(f)
        else:
            self.feedback_data = []
    
    def save_feedback_data(self):
        """Save feedback data to file"""
        with open(self.feedback_file, 'w', encoding='utf-8') as f:
            json.dump(self.feedback_data, f, ensure_ascii=False, indent=2)
    
    def collect_feedback(self, user_id: str, interaction_summary: str, 
                        languages_used: List[str], satisfaction_rating: int,
                        comments: str, feedback_factors: Dict[str, int]):
        """Collect structured feedback from user"""
        
        feedback_entry = {
            "user_id": user_id,
            "timestamp": datetime.now().isoformat(),
            "interaction_summary": interaction_summary,
            "languages_used": languages_used,
            "satisfaction_rating": satisfaction_rating,
            "comments": comments,
            "feedback_factors": feedback_factors,
            "session_id": st.session_state.get('session_id', 'unknown')
        }
        
        self.feedback_data.append(feedback_entry)
        self.save_feedback_data()
        
        return feedback_entry
    
    def get_feedback_summary(self) -> Dict:
        """Generate summary statistics from feedback data"""
        if not self.feedback_data:
            return {"total_feedback": 0}
        
        df = pd.DataFrame(self.feedback_data)
        
        summary = {
            "total_feedback": len(self.feedback_data),
            "average_satisfaction": df['satisfaction_rating'].mean(),
            "language_usage": {},
            "common_issues": [],
            "positive_feedback": [],
            "satisfaction_distribution": df['satisfaction_rating'].value_counts().to_dict()
        }
        
        # Analyze language usage
        all_languages = []
        for languages in df['languages_used']:
            all_languages.extend(languages)
        
        from collections import Counter
        summary["language_usage"] = dict(Counter(all_languages))
        
        # Analyze feedback factors
        if 'feedback_factors' in df.columns:
            factor_scores = {}
            for factors in df['feedback_factors']:
                for factor, score in factors.items():
                    if factor not in factor_scores:
                        factor_scores[factor] = []
                    factor_scores[factor].append(score)
            
            summary["factor_averages"] = {
                factor: sum(scores) / len(scores) 
                for factor, scores in factor_scores.items()
            }
        
        return summary

def render_feedback_form():
    """Render the feedback collection form"""
    st.markdown("## 📝 User Feedback")
    st.markdown("Help us improve the Sarvam Proverb Guide by sharing your experience!")
    
    with st.form("feedback_form"):
        # User Information
        col1, col2 = st.columns(2)
        with col1:
            user_id = st.text_input("User ID (can be anonymous)", placeholder="e.g., User_001")
        with col2:
            session_id = st.text_input("Session ID", value=st.session_state.get('session_id', ''))
        
        # Interaction Summary
        interaction_summary = st.text_area(
            "Describe your interaction",
            placeholder="What did you use the assistant for? What proverbs did you add or validate?",
            height=100
        )
        
        # Languages Used
        languages_used = st.multiselect(
            "Languages you used",
            options=["Hindi", "Tamil", "Telugu", "Bengali", "Gujarati", "Marathi", 
                    "Kannada", "Malayalam", "Punjabi", "Odia", "English"],
            help="Select all languages you interacted with"
        )
        
        # Satisfaction Rating
        satisfaction_rating = st.slider(
            "Overall Satisfaction",
            min_value=1,
            max_value=5,
            value=3,
            help="Rate your overall experience (1 = Poor, 5 = Excellent)"
        )
        
        # Feedback Factors
        st.markdown("**Rate specific aspects (1 = Poor, 5 = Excellent):**")
        col1, col2 = st.columns(2)
        
        with col1:
            accuracy = st.slider("Accuracy", 1, 5, 3)
            clarity = st.slider("Clarity & Coherence", 1, 5, 3)
            usefulness = st.slider("Usefulness/Helpfulness", 1, 5, 3)
            tone = st.slider("Tone & Persona", 1, 5, 3)
            response_speed = st.slider("Response Speed", 1, 5, 3)
        
        with col2:
            error_handling = st.slider("Error Handling/Fallback", 1, 5, 3)
            engagement = st.slider("Engagement", 1, 5, 3)
            ease_of_use = st.slider("Ease of Use", 1, 5, 3)
            bias_fairness = st.slider("Bias/Fairness", 1, 5, 3)
            overall_experience = st.slider("Overall Experience", 1, 5, 3)
        
        feedback_factors = {
            "accuracy": accuracy,
            "clarity": clarity,
            "usefulness": usefulness,
            "tone": tone,
            "response_speed": response_speed,
            "error_handling": error_handling,
            "engagement": engagement,
            "ease_of_use": ease_of_use,
            "bias_fairness": bias_fairness,
            "overall_experience": overall_experience
        }
        
        # Comments
        comments = st.text_area(
            "Additional Comments",
            placeholder="What did you like most/least? Any suggestions for improvement?",
            height=100
        )
        
        # Submit Button
        submitted = st.form_submit_button("Submit Feedback", type="primary")
        
        if submitted:
            if not user_id:
                st.error("Please provide a User ID")
                return
            
            if not interaction_summary:
                st.error("Please describe your interaction")
                return
            
            if not languages_used:
                st.error("Please select at least one language")
                return
            
            # Collect feedback
            collector = FeedbackCollector()
            feedback_entry = collector.collect_feedback(
                user_id=user_id,
                interaction_summary=interaction_summary,
                languages_used=languages_used,
                satisfaction_rating=satisfaction_rating,
                comments=comments,
                feedback_factors=feedback_factors
            )
            
            st.success("✅ Thank you for your feedback! Your input helps us improve the system.")
            
            # Show summary
            with st.expander("Your Feedback Summary"):
                st.write(f"**User ID:** {feedback_entry['user_id']}")
                st.write(f"**Satisfaction Rating:** {feedback_entry['satisfaction_rating']}/5")
                st.write(f"**Languages Used:** {', '.join(feedback_entry['languages_used'])}")
                st.write(f"**Timestamp:** {feedback_entry['timestamp']}")

def render_feedback_analysis():
    """Render feedback analysis dashboard"""
    st.markdown("## 📊 Feedback Analysis")
    
    collector = FeedbackCollector()
    summary = collector.get_feedback_summary()
    
    if summary["total_feedback"] == 0:
        st.info("No feedback data available yet.")
        return
    
    # Overall Statistics
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Feedback", summary["total_feedback"])
    with col2:
        st.metric("Average Satisfaction", f"{summary['average_satisfaction']:.1f}/5")
    with col3:
        st.metric("Languages Tested", len(summary["language_usage"]))
    
    # Language Usage
    st.markdown("### Language Usage")
    if summary["language_usage"]:
        lang_df = pd.DataFrame(
            list(summary["language_usage"].items()),
            columns=["Language", "Usage Count"]
        )
        st.bar_chart(lang_df.set_index("Language"))
    
    # Satisfaction Distribution
    st.markdown("### Satisfaction Distribution")
    if summary["satisfaction_distribution"]:
        sat_df = pd.DataFrame(
            list(summary["satisfaction_distribution"].items()),
            columns=["Rating", "Count"]
        )
        st.bar_chart(sat_df.set_index("Rating"))
    
    # Factor Averages
    if "factor_averages" in summary:
        st.markdown("### Factor Averages")
        factor_df = pd.DataFrame(
            list(summary["factor_averages"].items()),
            columns=["Factor", "Average Score"]
        )
        factor_df = factor_df.sort_values("Average Score", ascending=False)
        st.bar_chart(factor_df.set_index("Factor"))
    
    # Recent Feedback
    st.markdown("### Recent Feedback")
    recent_feedback = collector.feedback_data[-5:] if collector.feedback_data else []
    
    for feedback in reversed(recent_feedback):
        with st.expander(f"Feedback from {feedback['user_id']} - {feedback['timestamp'][:10]}"):
            st.write(f"**Satisfaction:** {feedback['satisfaction_rating']}/5")
            st.write(f"**Languages:** {', '.join(feedback['languages_used'])}")
            st.write(f"**Interaction:** {feedback['interaction_summary']}")
            if feedback['comments']:
                st.write(f"**Comments:** {feedback['comments']}")

def main():
    """Main feedback system interface"""
    st.set_page_config(
        page_title="User Feedback System",
        page_icon="📝",
        layout="wide"
    )
    
    st.title("📝 Sarvam Proverb Guide - User Feedback System")
    
    tab1, tab2 = st.tabs(["Submit Feedback", "View Analysis"])
    
    with tab1:
        render_feedback_form()
    
    with tab2:
        render_feedback_analysis()

if __name__ == "__main__":
    main()
