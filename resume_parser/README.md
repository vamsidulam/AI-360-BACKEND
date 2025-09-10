# AI-Powered Resume Parser

A Flask-based service that uses Google Gemini AI to extract structured data from resumes (PDF and DOCX formats).

## Features

- **AI-Powered Parsing**: Uses Google Gemini 1.5 Flash for accurate resume data extraction
- **Multiple Formats**: Supports PDF and DOCX files
- **Structured Output**: Returns JSON with extracted data including:
  - Full Name
  - Email
  - Phone Number
  - Skills (array)
  - Education (array)
  - Work Experience (array)
  - Projects (array)
- **CORS Enabled**: Ready for frontend integration
- **Error Handling**: Robust error handling and file cleanup

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Environment Variables**:
   Create a `.env` file in the resume_parser directory:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   RESUME_PARSER_PORT=5001
   ```

3. **Start the Service**:
   ```bash
   python start.py
   ```

## API Endpoints

### POST /upload
Upload and parse a resume file.

**Request**:
- Method: `POST`
- Content-Type: `multipart/form-data`
- Body: Form data with `file` field containing PDF or DOCX

**Response**:
```json
{
  "success": true,
  "resume_data": {
    "Full Name": "John Doe",
    "Email": "john@example.com",
    "Phone Number": "+91 9876543210",
    "Skills": ["Python", "Django", "React"],
    "Education": ["B.Tech in CSE, 2019"],
    "Work Experience": ["Software Engineer at XYZ (2019-2022)"],
    "Projects": ["Project A", "Project B"]
  },
  "message": "Resume parsed successfully using AI"
}
```

### GET /health
Health check endpoint.

**Response**:
```json
{
  "status": "healthy",
  "service": "AI Resume Parser"
}
```

## Integration with Frontend

The service is designed to work with the existing frontend. Update the resume upload endpoint in your frontend to point to:

```
http://localhost:5001/upload
```

## Error Handling

The service handles various error scenarios:
- Invalid file formats
- File extraction failures
- OpenAI API errors
- JSON parsing errors

All errors return appropriate HTTP status codes and error messages.

## File Management

- Files are temporarily saved during processing
- Automatic cleanup after processing
- Upload folder is created automatically

## Security

- File type validation
- Temporary file cleanup
- CORS configuration for frontend integration
