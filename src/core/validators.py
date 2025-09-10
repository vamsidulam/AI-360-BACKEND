import re
from typing import Optional


def parse_github_username_from_url(github_url: str) -> str:
    """Extract GitHub username from GitHub URL"""
    if not github_url:
        return ""
    
    # Handle different GitHub URL formats
    patterns = [
        r"github\.com/([^/]+)/?$",  # github.com/username
        r"github\.com/([^/]+)/[^/]+/?$",  # github.com/username/repo
        r"@([^/]+)",  # @username
    ]
    
    for pattern in patterns:
        match = re.search(pattern, github_url)
        if match:
            return match.group(1)
    
    # If no pattern matches, try to extract from the end of the URL
    parts = github_url.rstrip('/').split('/')
    if parts:
        return parts[-1]
    
    return ""


def parse_codechef_handle_from_url(codechef_url: str) -> str:
    """Extract CodeChef handle from CodeChef URL"""
    if not codechef_url:
        return ""
    
    # Handle different CodeChef URL formats
    patterns = [
        r"codechef\.com/users/([^/]+)/?$",  # codechef.com/users/handle
        r"codechef\.com/users/([^/]+)/[^/]+/?$",  # codechef.com/users/handle/...
    ]
    
    for pattern in patterns:
        match = re.search(pattern, codechef_url)
        if match:
            return match.group(1)
    
    # If no pattern matches, try to extract from the end of the URL
    parts = codechef_url.rstrip('/').split('/')
    if parts:
        return parts[-1]
    
    return ""


def parse_linkedin_username_from_url(linkedin_url: str) -> str:
    """Extract LinkedIn username from LinkedIn URL"""
    if not linkedin_url:
        return ""
    
    # Handle different LinkedIn URL formats
    patterns = [
        r"linkedin\.com/in/([^/]+)/?$",  # linkedin.com/in/username
        r"linkedin\.com/in/([^/]+)/[^/]+/?$",  # linkedin.com/in/username/...
    ]
    
    for pattern in patterns:
        match = re.search(pattern, linkedin_url)
        if match:
            return match.group(1)
    
    return ""


def validate_email(email: str) -> bool:
    """Validate email format"""
    if not email:
        return False
    
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_url(url: str) -> bool:
    """Validate URL format"""
    if not url:
        return False
    
    pattern = r'^https?://(?:[-\w.])+(?:[:\d]+)?(?:/(?:[\w/_.])*(?:\?(?:[\w&=%.])*)?(?:#(?:[\w.])*)?)?$'
    return bool(re.match(pattern, url))


def sanitize_filename(filename: str) -> str:
    """Sanitize filename for safe storage"""
    if not filename:
        return ""
    
    # Remove or replace unsafe characters
    filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
    filename = re.sub(r'\s+', '_', filename)
    filename = filename.strip('._')
    
    return filename[:255]  # Limit length
