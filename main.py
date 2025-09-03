#!/usr/bin/env python3
"""
AI-Powered Chatbot and Resume Scanner
Using Google's Gemini API

Features:
- Chatbot mode for general conversations
- Resume analysis mode for PDF resume scanning
- Secure API key management through environment variables
"""

import os
import sys
from typing import Optional, Dict, Any
import google.generativeai as genai
import PyPDF2
from io import BytesIO


class ResumeAnalyzer:
    """Handles PDF resume parsing and AI analysis"""
    
    def __init__(self, model):
        self.model = model
    
    def extract_text_from_pdf(self, file_path: str) -> str:
        """Extract text content from PDF file"""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
                return text.strip()
        except Exception as e:
            raise Exception(f"Failed to extract text from PDF: {str(e)}")
    
    def analyze_resume(self, resume_text: str) -> Dict[str, str]:
        """Analyze resume text using AI and return structured feedback"""
        
        analysis_prompt = f"""
        Please analyze the following resume and provide detailed feedback in the following format:

        **SKILLS AND STRENGTHS:**
        - List the key technical skills, soft skills, and strengths you identify
        - Highlight notable achievements and experiences

        **WEAK POINTS:**
        - Identify areas that could be improved
        - Point out missing information or gaps
        - Suggest areas for skill development

        **SUGGESTED IMPROVEMENTS:**
        - Provide specific recommendations to enhance the resume
        - Suggest formatting, content, or structural improvements
        - Recommend additional skills or experiences to develop

        **BEST MATCHING JOB ROLES:**
        - Based on the skills and experience, suggest 5-7 job roles that would be a good fit
        - Include both current level positions and potential growth opportunities

        Resume Text:
        {resume_text}
        """
        
        try:
            response = self.model.generate_content(analysis_prompt)
            return {
                "analysis": response.text,
                "status": "success"
            }
        except Exception as e:
            return {
                "analysis": f"Error analyzing resume: {str(e)}",
                "status": "error"
            }


class ChatBot:
    """Handles general chatbot conversations"""
    
    def __init__(self, model):
        self.model = model
        self.conversation_history = []
    
    def chat(self, user_input: str) -> str:
        """Process user input and return AI response"""
        try:
            # Add user input to history
            self.conversation_history.append(f"User: {user_input}")
            
            # Create context with conversation history
            context = "\n".join(self.conversation_history[-10:])  # Keep last 10 exchanges
            
            response = self.model.generate_content(f"Previous conversation:\n{context}\n\nPlease respond to the latest user message.")
            
            ai_response = response.text
            self.conversation_history.append(f"AI: {ai_response}")
            
            return ai_response
        except Exception as e:
            return f"Sorry, I encountered an error: {str(e)}"
    
    def reset_conversation(self):
        """Clear conversation history"""
        self.conversation_history = []


class AIApp:
    """Main application class"""
    
    def __init__(self):
        self.model = None
        self.chatbot = None
        self.resume_analyzer = None
        self.setup_ai()
    
    def setup_ai(self):
        """Initialize Google Gemini AI"""
        try:
            # Get API key from environment
            api_key = os.getenv('GEMINI_API_KEY')
            if not api_key:
                print("❌ Error: GEMINI_API_KEY not found in environment variables.")
                print("Please set your Google Gemini API key in Replit Secrets:")
                print("1. Go to Secrets tab in Replit")
                print("2. Add key: GEMINI_API_KEY")
                print("3. Add your Google AI Studio API key as the value")
                print("4. Restart the application")
                sys.exit(1)
            
            # Configure Gemini
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel('gemini-1.5-flash')
            
            # Initialize components
            self.chatbot = ChatBot(self.model)
            self.resume_analyzer = ResumeAnalyzer(self.model)
            
            print("✅ AI system initialized successfully!")
            
        except Exception as e:
            print(f"❌ Failed to initialize AI: {str(e)}")
            print("Please check your API key and internet connection.")
            sys.exit(1)
    
    def show_menu(self):
        """Display main menu options"""
        print("\n" + "="*50)
        print("🤖 AI-Powered Chatbot & Resume Scanner")
        print("="*50)
        print("Choose an option:")
        print("  📱 'chat'   → Start chatbot conversation")
        print("  📄 'resume' → Analyze a PDF resume")
        print("  🚪 'exit'   → Quit application")
        print("="*50)
    
    def chatbot_mode(self):
        """Run chatbot conversation mode"""
        print("\n🤖 Chatbot Mode Started!")
        print("Type 'back' to return to main menu")
        print("-" * 40)
        
        self.chatbot.reset_conversation()
        
        while True:
            user_input = input("\nYou: ").strip()
            
            if user_input.lower() == 'back':
                print("Returning to main menu...")
                break
            
            if not user_input:
                print("Please enter a message.")
                continue
            
            print("AI: ", end="")
            response = self.chatbot.chat(user_input)
            print(response)
    
    def resume_mode(self):
        """Run resume analysis mode"""
        print("\n📄 Resume Analysis Mode!")
        print("Type 'back' to return to main menu")
        print("-" * 40)
        
        while True:
            file_path = input("\nEnter PDF file path (or 'back' to return): ").strip()
            
            if file_path.lower() == 'back':
                print("Returning to main menu...")
                break
            
            if not file_path:
                print("Please enter a valid file path.")
                continue
            
            if not os.path.exists(file_path):
                print(f"❌ File not found: {file_path}")
                continue
            
            if not file_path.lower().endswith('.pdf'):
                print("❌ Please provide a PDF file.")
                continue
            
            try:
                print("📖 Extracting text from PDF...")
                resume_text = self.resume_analyzer.extract_text_from_pdf(file_path)
                
                if not resume_text.strip():
                    print("❌ No text found in PDF. The file might be an image-based PDF.")
                    continue
                
                print("🔍 Analyzing resume with AI...")
                result = self.resume_analyzer.analyze_resume(resume_text)
                
                if result["status"] == "success":
                    print("\n" + "="*60)
                    print("📊 RESUME ANALYSIS RESULTS")
                    print("="*60)
                    print(result["analysis"])
                    print("="*60)
                else:
                    print(f"❌ {result['analysis']}")
                
            except Exception as e:
                print(f"❌ Error processing resume: {str(e)}")
            
            print("\nAnalysis complete! You can analyze another resume or go back.")
    
    def run(self):
        """Main application loop"""
        print("🚀 Starting AI-Powered Chatbot & Resume Scanner...")
        
        while True:
            self.show_menu()
            choice = input("\nEnter your choice: ").strip().lower()
            
            if choice == 'chat':
                self.chatbot_mode()
            elif choice == 'resume':
                self.resume_mode()
            elif choice == 'exit':
                print("\n👋 Thank you for using the AI-Powered Chatbot & Resume Scanner!")
                print("Goodbye!")
                break
            else:
                print("❌ Invalid choice. Please enter 'chat', 'resume', or 'exit'.")


def main():
    """Entry point of the application"""
    try:
        app = AIApp()
        app.run()
    except KeyboardInterrupt:
        print("\n\n👋 Application interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\n❌ Unexpected error: {str(e)}")
        print("Please check your setup and try again.")


if __name__ == "__main__":
    main()