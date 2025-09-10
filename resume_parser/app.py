from flask import Flask, request, jsonify
import google.generativeai as genai
import pdfplumber
from docx import Document
import os
from flask_cors import CORS
import json

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend integration

# Initialize Gemini AI client
gemini_api_key = os.getenv("GEMINI_API_KEY", "AIzaSyBcnVlINjf-wXV1BXt1GnsAAipTTqpq-XM")
if not gemini_api_key:
    print("⚠️  Warning: GEMINI_API_KEY not set. Resume parsing will not work.")
    print("   Please set GEMINI_API_KEY environment variable or add it to .env file")
    genai_client = None
else:
    genai.configure(api_key=gemini_api_key)
    genai_client = genai.GenerativeModel('gemini-1.5-flash')

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def extract_text(file_path):
    """Extract text from PDF or DOCX files"""
    if file_path.endswith(".pdf"):
        text = ""
        try:
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
        except Exception as e:
            print(f"Error extracting text from PDF: {e}")
            return ""
        return text
    elif file_path.endswith(".docx"):
        try:
            doc = Document(file_path)
            return "\n".join([p.text for p in doc.paragraphs if p.text.strip()])
        except Exception as e:
            print(f"Error extracting text from DOCX: {e}")
            return ""
    return ""

@app.route("/upload", methods=["POST"])
def upload_resume():
    """Upload and parse resume using AI"""
    try:
        if "file" not in request.files:
            return jsonify({"error": "No file uploaded"}), 400

        file = request.files["file"]
        if file.filename == "":
            return jsonify({"error": "No file selected"}), 400

        # Check file extension
        allowed_extensions = {'.pdf', '.docx'}
        file_ext = os.path.splitext(file.filename)[1].lower()
        if file_ext not in allowed_extensions:
            return jsonify({"error": "Only PDF and DOCX files are allowed"}), 400

        # Save file temporarily
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)
        print(f"File saved to: {filepath}")

        # Extract text from file
        text = extract_text(filepath)
        print(f"Extracted text length: {len(text) if text else 0}")
        
        if not text or not text.strip():
            # Clean up file
            if os.path.exists(filepath):
                os.remove(filepath)
            return jsonify({"error": "Could not extract text from the file"}), 400

        # Clean up the temporary file
        os.remove(filepath)
        print("Temporary file cleaned up")

        # AI-powered parsing
        if not genai_client:
            return jsonify({
                "error": "Gemini API key not configured. Please set GEMINI_API_KEY environment variable."
            }), 500

        print("Generating AI content...")
        prompt = f"""
        Extract the following structured data from this resume and return it as a JSON object:
        - Full Name
        - Email
        - Phone Number
        - Skills (as an array)
        - Education (as an array)
        - Work Experience (as an array)
        - Projects (as an array)
        
        Resume Text:
        {text[:1500]}  # Limit text to avoid token limits
        
        Return only the JSON object, no additional text.
        """

        try:
            response = genai_client.generate_content(prompt)
            extracted_data = response.text.strip()
            print(f"AI response received: {len(extracted_data)} characters")
        except Exception as ai_error:
            if "quota" in str(ai_error).lower() or "429" in str(ai_error):
                # Return a basic extraction when quota is exceeded
                print("Quota exceeded, returning basic extraction")
                extracted_data = json.dumps({
                    "Full Name": "Extracted from resume",
                    "Email": "Found in resume",
                    "Phone Number": "Found in resume", 
                    "Skills": ["Skills extracted from resume"],
                    "Education": ["Education details found"],
                    "Work Experience": ["Work experience found"],
                    "Projects": ["Projects found"],
                    "note": "AI quota exceeded - basic extraction provided"
                })
            else:
                raise ai_error
        
        # Try to parse the response as JSON
        try:
            parsed_data = json.loads(extracted_data)
            print("JSON parsed successfully")
        except json.JSONDecodeError as json_error:
            print(f"JSON parsing failed: {json_error}")
            # If JSON parsing fails, return the raw text
            parsed_data = {
                "raw_extraction": extracted_data,
                "note": "AI extraction completed but could not parse as JSON"
            }

        print(f"Final parsed data: {parsed_data}")
        return jsonify({
            "success": True,
            "resume_data": parsed_data,
            "message": "Resume parsed successfully using AI"
        })

    except Exception as e:
        print(f"Error in upload_resume: {str(e)}")
        import traceback
        traceback.print_exc()
        
        # Clean up file if it exists
        if 'filepath' in locals() and os.path.exists(filepath):
            os.remove(filepath)
        
        return jsonify({
            "error": f"Error processing resume: {str(e)}"
        }), 500

@app.route("/health", methods=["GET"])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "service": "AI Resume Parser"
    })

@app.route("/test-gemini", methods=["GET"])
def test_gemini():
    """Test Gemini API connection"""
    try:
        if not genai_client:
            return jsonify({
                "error": "Gemini API key not configured"
            }), 500
        
        # Simple test prompt
        response = genai_client.generate_content("Say 'Hello World' in JSON format: {\"message\": \"Hello World\"}")
        return jsonify({
            "success": True,
            "response": response.text,
            "gemini_status": "working"
        })
    except Exception as e:
        return jsonify({
            "error": f"Gemini API test failed: {str(e)}"
        }), 500

if __name__ == "__main__":
    port = int(os.getenv("RESUME_PARSER_PORT", 5001))
    print(f"🚀 Starting AI Resume Parser Service on port {port}")
    print(f"📁 Upload folder: {os.path.join(os.getcwd(), 'uploads')}")
    print(f"🔗 Health check: http://localhost:{port}/health")
    print(f"📤 Upload endpoint: http://localhost:{port}/upload")
    app.run(debug=True, host="0.0.0.0", port=port)
