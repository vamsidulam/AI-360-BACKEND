# Recent Jobs Endpoint Documentation

## Overview

The `/jobprofiles/recent` endpoint has been updated to use RapidAPI for fetching real job data from job-search-api1.p.rapidapi.com. The endpoint now provides access to actual job postings with fallback to mock data if the API is unavailable.

## API Key Configuration

The endpoint uses the following RapidAPI configuration:
- **API Key**: `457d347927msh500f993c45bbd18p10b2e2jsn78a730bf83b5`
- **Host**: `job-search-api1.p.rapidapi.com`
- **Endpoint**: `https://job-search-api1.p.rapidapi.com/search`

## Endpoint Details

### GET `/jobprofiles/recent`

Get job profiles posted in the last 24 hours using RapidAPI.

#### Query Parameters

- **limit** (optional, default: 10): Number of results to return (1-50)
- **location** (optional): Job location (e.g., 'San Francisco, CA')
- **keyword** (optional): Job keyword or title

#### Example Requests

```bash
# Get recent jobs (default)
GET /jobprofiles/recent

# Get 5 most recent jobs
GET /jobprofiles/recent?limit=5

# Get Python jobs in San Francisco
GET /jobprofiles/recent?keyword=python&location=San Francisco

# Get remote frontend jobs
GET /jobprofiles/recent?keyword=frontend&location=Remote

# Get data scientist jobs
GET /jobprofiles/recent?keyword=data scientist&limit=10
```

#### Response Format

```json
{
  "success": true,
  "data": {
    "profiles": [
      {
        "id": "job_id",
        "title": "Software Engineer",
        "company": "Tech Company",
        "location": "San Francisco, CA",
        "type": "Full-time",
        "salary": "$120,000 - $150,000",
        "description": "Job description...",
        "requirements": [],
        "skills": [],
        "posted_date": "2025-01-15",
        "experience_level": "mid-level",
        "remote_friendly": true,
        "job_url": "https://jobs.google.com/...",
        "company_logo": "https://...",
        "job_highlights": {},
        "job_benefits": [],
        "job_required_skills": [],
        "job_required_qualifications": []
      }
    ],
    "total": 10,
    "timeframe": "last_24_hours",
    "current_time": "2025-01-15T10:30:00",
    "twenty_four_hours_ago": "2025-01-14T10:30:00",
    "api_source": "rapidapi",
    "query_params": {
      "keyword": "python",
      "location": "San Francisco",
      "limit": 10
    }
  },
  "message": "Found 10 jobs posted in the last 24 hours",
  "source": "rapidapi",
  "timestamp": "2025-01-15T10:30:00"
}
```

#### Response Fields

- **success**: Boolean indicating if the request was successful
- **data.profiles**: Array of job profiles
- **data.total**: Total number of jobs returned
- **data.timeframe**: Timeframe for the search (always "last_24_hours")
- **data.current_time**: Current timestamp
- **data.twenty_four_hours_ago**: Timestamp from 24 hours ago
- **data.api_source**: Source of the data ("rapidapi" or "mock_fallback")
- **data.query_params**: The query parameters used for the search
- **message**: Human-readable message about the results
- **source**: Data source indicator
- **timestamp**: Response timestamp

## Job Profile Fields

Each job profile contains the following fields:

- **id**: Unique job identifier
- **title**: Job title
- **company**: Company name
- **location**: Job location
- **type**: Employment type (Full-time, Part-time, etc.)
- **salary**: Salary range or information
- **description**: Job description
- **requirements**: Array of job requirements (from API if available)
- **skills**: Array of required skills (from API if available)
- **posted_date**: Date when the job was posted
- **experience_level**: Experience level (default: "mid-level")
- **remote_friendly**: Boolean indicating if remote work is available
- **job_url**: Direct link to the job posting
- **company_logo**: Company logo URL
- **job_highlights**: Additional job highlights
- **job_benefits**: Array of job benefits
- **job_required_skills**: Required skills from API
- **job_required_qualifications**: Required qualifications from API

## Fallback Mechanism

The endpoint includes a robust fallback mechanism:

1. **Primary**: Attempts to fetch data from RapidAPI
2. **Fallback**: If RapidAPI fails or returns no results, falls back to mock data
3. **Error Handling**: Gracefully handles API timeouts, errors, and connection issues

The `api_source` field in the response indicates which data source was used:
- `"rapidapi"`: Data came from RapidAPI
- `"mock_fallback"`: Data came from mock data due to API failure

## Error Handling

The endpoint handles various error scenarios:

- **API Timeout**: Falls back to mock data
- **API Errors**: Falls back to mock data
- **Network Issues**: Falls back to mock data
- **Invalid Parameters**: Returns appropriate error messages
- **No Results**: Returns empty array with appropriate message

## Rate Limiting

The RapidAPI service may have rate limits. The endpoint includes:
- 30-second timeout for API requests
- Error handling for rate limit responses
- Graceful fallback to mock data

## Testing

Use the provided test scripts to verify the integration:

```bash
# Test RapidAPI integration
python backend/test_rapidapi_jobs.py

# Test the endpoint
python backend/src/tests/test_rapidapi_integration.py
```

## Usage Examples

### Frontend Integration

```javascript
// Fetch recent jobs
const response = await fetch('/jobprofiles/recent?limit=10');
const data = await response.json();

// Fetch Python jobs in San Francisco
const response = await fetch('/jobprofiles/recent?keyword=python&location=San Francisco&limit=5');
const data = await response.json();

// Display jobs
data.data.profiles.forEach(job => {
  console.log(`${job.title} at ${job.company} - ${job.location}`);
});
```

### cURL Examples

```bash
# Basic request
curl "http://localhost:8000/jobprofiles/recent"

# With parameters
curl "http://localhost:8000/jobprofiles/recent?keyword=python&location=San Francisco&limit=5"

# Get JSON response
curl -H "Accept: application/json" "http://localhost:8000/jobprofiles/recent"
```

## Notes

- The endpoint filters jobs to only show those posted in the last 24 hours
- If no jobs are found in the last 24 hours, it may return an empty array
- The API key is configured in the application and should be kept secure
- Mock data is used as fallback to ensure the endpoint always returns a response
- The endpoint is designed to be resilient and handle various failure scenarios
