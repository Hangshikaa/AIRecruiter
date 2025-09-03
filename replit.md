# AI-Powered Resume Scanner and Chatbot

## Overview

This is a Python-based application that provides AI-powered resume analysis and general chatbot functionality using Google's Gemini API. The system can extract text from PDF resumes and provide structured feedback on skills, strengths, weaknesses, and improvement recommendations. It also supports general conversational interactions through a chatbot interface.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Core Components
The application is built around a single-file architecture with two main functional areas:

**ResumeAnalyzer Class**: Handles PDF processing and AI-based resume analysis
- PDF text extraction using PyPDF2 library
- Structured AI analysis with predefined prompt templates
- Error handling for file processing operations

**AI Integration**: Utilizes Google's Gemini generative AI model
- Secure API key management through environment variables
- Dual-mode operation (chatbot and resume analysis)
- Structured prompt engineering for consistent analysis output

### Design Patterns
**Single Responsibility**: The ResumeAnalyzer class is focused solely on PDF processing and resume analysis, while AI model interactions are handled separately.

**Error Handling**: Comprehensive exception handling for file operations and API interactions to ensure graceful failure recovery.

**Environment-based Configuration**: API credentials and configuration are managed through environment variables for security and deployment flexibility.

### Data Flow
1. PDF files are processed locally using PyPDF2 to extract text content
2. Extracted text is sent to Google's Gemini API with structured prompts
3. AI responses are formatted and returned with categorized feedback
4. The system can switch between resume analysis and general chatbot modes

## External Dependencies

### AI Services
- **Google Gemini API**: Primary AI service for text generation and analysis
  - Used for resume analysis and general conversational AI
  - Requires API key authentication

### Python Libraries
- **google-generativeai**: Official Google SDK for Gemini API integration
- **PyPDF2**: PDF text extraction and parsing
- **Built-in libraries**: os, sys, typing, io for system operations and type hints

### File System Dependencies
- Local PDF file access for resume processing
- Environment variable support for secure configuration management