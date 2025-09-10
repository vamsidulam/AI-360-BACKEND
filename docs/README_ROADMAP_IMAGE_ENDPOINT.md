# Career Roadmap Image Endpoint - Flowchart Generation

A new endpoint that generates **visual flowchart images** from career roadmaps using **Kroki API**. This endpoint takes the AI-generated roadmap text and converts it into a beautiful, professional flowchart diagram.

## 🎯 Roadmap Image Endpoint

**GET** `/jobprofiles/roadmap/image`

Generates a career roadmap using Gemini AI, converts it to Mermaid flowchart format, and creates a visual image using Kroki API.

## 📋 Parameters

- **job_title** (required): Job title to generate roadmap for
- **description** (optional): Job description
- **skills** (optional): Comma-separated list of skills
- **requirements** (optional): Comma-separated list of requirements

## 🔧 Usage Examples

### Get roadmap image for Software Engineer
```bash
curl "http://localhost:8000/jobprofiles/roadmap/image?job_title=Software Engineer"
```

### Get roadmap image with custom parameters
```bash
curl "http://localhost:8000/jobprofiles/roadmap/image?job_title=Data Scientist&description=Analyze data and build machine learning models&skills=Python, R, SQL, Machine Learning, Statistics&requirements=Master degree, 3+ years experience, Strong analytical skills"
```

### Get roadmap image for Machine Learning Engineer
```bash
curl "http://localhost:8000/jobprofiles/roadmap/image?job_title=Machine Learning Engineer&description=Build and deploy machine learning models at scale&skills=Python, TensorFlow, PyTorch, AWS, Kubernetes, MLOps&requirements=5+ years of ML/AI experience, Strong Python programming skills"
```

## 📊 Response Format

```json
{
  "success": true,
  "data": {
    "job_title": "Software Engineer",
    "roadmap_text": "## Career Roadmap: Software Engineer\n\nThis roadmap outlines a path to becoming a Software Engineer...",
    "mermaid_code": "graph TD\n    A[Start: Software Engineer Career Path] --> B[Foundation Skills<br/>0-6 months]\n    B --> C[Core Competencies<br/>6-12 months]\n    ...",
    "flowchart_image_url": "https://kroki.io/mermaid/svg/eJyFks2OmzAURvd9iiuNppuCGsgwk0bVSOEnBKmqoqE7NA...",
    "generated_at": "2025-08-23T04:55:43.357179",
    "ai_model": "Gemini Pro",
    "image_service": "Kroki API",
    "input_data": {
      "description": "We are looking for a Software Engineer...",
      "skills": "Python, JavaScript, React, AWS, Docker, Kubernetes",
      "requirements": "5+ years of software development experience..."
    }
  },
  "message": "Career roadmap flowchart image generated successfully for Software Engineer",
  "source": "gemini_ai_kroki",
  "timestamp": "2025-08-23T04:55:43.357179"
}
```

## 🎨 Flowchart Structure

The generated flowchart includes:

### Main Career Path
1. **Start Node**: Career path beginning
2. **Foundation Skills** (0-6 months): Basic programming concepts
3. **Core Competencies** (6-12 months): Advanced programming skills
4. **Advanced Skills** (1-2 years): Specialized technologies
5. **Specialization Areas** (2-3 years): Domain expertise
6. **Leadership & Growth** (3+ years): Mentorship and leadership

### Supporting Elements
- **Learning Resources**: Courses, books, certifications
- **Practical Projects**: Portfolio building
- **Networking & Community**: Professional connections

### Visual Styling
- **Start/End Nodes**: Blue styling with thick borders
- **Phase Nodes**: Purple styling for career phases
- **Support Nodes**: Green styling for supporting elements

## 🚀 Features

- **AI-Powered**: Uses Google Gemini 1.5 Flash model for roadmap generation
- **Visual Flowcharts**: Converts text roadmaps to Mermaid diagrams
- **Professional Images**: Generates high-quality SVG images via Kroki API
- **Smart Data Lookup**: Auto-fills job details from mock data
- **Customizable**: Accepts custom job descriptions and requirements
- **Structured Layout**: Clear visual hierarchy and flow
- **Color-Coded**: Different colors for different node types

## 🛠️ Technical Details

### API Configuration
```python
GEMINI_API_KEY = 'AIzaSyBcnVlINjf-wXV1BXt1GnsAAipTTqpq-XM'
KROKI_API_KEY = 'https://kroki.io/plantuml/svg/eNpljzEPgjAQhff-iguTDFQlcYMmuru5mwNO0tCWhjY6GP-7LRJTdHvv7r67d26QxuKEGiY0gyML5Y65b7GzEvblIalYbQfs6SK9oqOSvdFkPCi6ecYmaj2aXhFkZ5QmgycD2Ogg-V3SI4_OyTjgR5OzVwqc0NECNEHydtR2NGH3TK2dHjtSP3zViPmQd9W2ERmgg-iv3jGW4MC5-L-wTEJdi1XeRENRiFWOtMfnrclriQ5gJD-Z3x9beAM='
```

### Image Generation Process
1. **Roadmap Generation**: Gemini AI creates detailed career roadmap
2. **Mermaid Conversion**: Text roadmap converted to Mermaid flowchart syntax
3. **Compression**: Mermaid code compressed using zlib
4. **Base64 Encoding**: Compressed data encoded to base64
5. **Kroki URL**: Final URL generated for image access

### Mermaid Code Example
```mermaid
graph TD
    A[Start: Software Engineer Career Path] --> B[Foundation Skills<br/>0-6 months]
    B --> C[Core Competencies<br/>6-12 months]
    C --> D[Advanced Skills<br/>1-2 years]
    D --> E[Specialization Areas<br/>2-3 years]
    E --> F[Leadership & Growth<br/>3+ years]
    
    %% Learning Resources
    B --> G[Learning Resources<br/>Courses, Books, Certifications]
    C --> G
    D --> G
    
    %% Practical Projects
    B --> H[Practical Projects<br/>Build Portfolio]
    C --> H
    D --> H
    
    %% Networking
    B --> I[Networking & Community<br/>Professional Connections]
    C --> I
    D --> I
    E --> I
    
    %% Styling
    classDef startEnd fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    classDef phase fill:#f3e5f5,stroke:#4a148c,stroke-width:2px
    classDef support fill:#e8f5e8,stroke:#1b5e20,stroke-width:2px
    
    class A,F startEnd
    class B,C,D,E phase
    class G,H,I support
```

## 🧪 Testing

### Run the comprehensive test script:
```bash
python test_roadmap_image.py
```

This tests:
- ✅ Basic roadmap image generation
- ✅ Custom parameters support
- ✅ Multiple job titles
- ✅ Full data integration
- ✅ Kroki URL accessibility
- ✅ Image content verification

## 📈 Current Status

✅ **AI Integration**: Gemini API working perfectly  
✅ **Mermaid Conversion**: Text to flowchart conversion working  
✅ **Kroki Integration**: Image generation via Kroki API working  
✅ **Visual Quality**: High-quality SVG images generated  
✅ **Smart Lookup**: Auto-fills job data from mock profiles  
✅ **Custom Parameters**: Accepts custom job details  
✅ **Error Handling**: Robust error management  
✅ **Testing**: Full test coverage with image verification  

## 🎯 Perfect for Visual Learners

This endpoint provides:
- **Visual Roadmaps**: Clear, professional flowchart diagrams
- **Career Guidance**: AI-powered roadmap generation
- **Professional Presentation**: High-quality images for portfolios
- **Easy Sharing**: Direct image URLs for sharing
- **Customizable**: Tailored to specific job requirements
- **Scalable**: Works for any job title or role

## 📋 Available Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API information |
| `/jobprofiles/recent` | GET | Get jobs posted in last 24 hours |
| `/jobprofiles/roadmap` | GET | Generate AI-powered career roadmap |
| `/jobprofiles/roadmap/image` | GET | **Generate career roadmap flowchart image** |
| `/chat` | POST | AI-powered chat assistant |
| `/docs` | GET | Interactive API documentation |

## 🔑 API Keys Used

- **RapidAPI Key**: `457d347927msh500f993c45bbd18p10b2e2jsn78a730bf83b5`
- **Gemini API Key**: `AIzaSyCnLH8EjsPZ-xpwq-7i8r8pviGxQqL8rYI`
- **Kroki API Key**: `https://kroki.io/plantuml/svg/eNpljzEPgjAQhff-iguTDFQlcYMmuru5mwNO0tCWhjY6GP-7LRJTdHvv7r67d26QxuKEGiY0gyML5Y65b7GzEvblIalYbQfs6SK9oqOSvdFkPCi6ecYmaj2aXhFkZ5QmgycD2Ogg-V3SI4_OyTjgR5OzVwqc0NECNEHydtR2NGH3TK2dHjtSP3zViPmQd9W2ERmgg-iv3jGW4MC5-L-wTEJdi1XeRENRiFWOtMfnrclriQ5gJD-Z3x9beAM=`

## 🖼️ Example Output

The endpoint generates beautiful flowchart images like:

```
📊 Mermaid Code Length: 902 characters
🖼️ Flowchart Image URL: https://kroki.io/mermaid/svg/eJyFks2OmzAURvd9iiuNppuCGsgwk0bVSOEnBKmqoqE7NA...
📏 Image size: 23044 bytes
Content-Type: image/svg+xml
```

## 🎉 Success!

The roadmap image endpoint is now fully functional and generates professional, visual career roadmaps! Perfect for job seekers who prefer visual learning and want to share their career paths in a professional format. 🚀
