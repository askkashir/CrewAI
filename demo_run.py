#!/usr/bin/env python
"""
Demo version of the Meeting → Jira → Code → Specs Agent Workflow
This shows what the output would look like without requiring an API key
"""

import os
import json
from pathlib import Path

def create_demo_outputs():
    """Create demo output files to show what the workflow would generate"""
    
    # Create output directories
    os.makedirs("outputs/plans", exist_ok=True)
    os.makedirs("outputs/tickets", exist_ok=True)
    os.makedirs("outputs/code", exist_ok=True)
    os.makedirs("outputs/specs", exist_ok=True)
    
    # Demo Project Plan
    demo_plan = {
        "project_overview": "Build a new user authentication system for web application with OAuth 2.0, JWT tokens, and multi-factor authentication support",
        "key_decisions": [
            "Use OAuth 2.0 with JWT tokens",
            "Support Google, GitHub, and email/password authentication",
            "4-week development timeline",
            "High priority for Q4 release",
            "Include comprehensive security testing",
            "Create staging environment for testing"
        ],
        "action_items": [
            {
                "task": "Design authentication system architecture",
                "owner": "Sarah (Tech Lead)",
                "deadline": "2025-10-03",
                "priority": "High"
            },
            {
                "task": "Create wireframes and mockups",
                "owner": "Mike (Designer)",
                "deadline": "2025-10-03",
                "priority": "High"
            },
            {
                "task": "Set up development environment",
                "owner": "Sarah (Tech Lead)",
                "deadline": "2025-10-04",
                "priority": "High"
            },
            {
                "task": "Create test cases and testing pipeline",
                "owner": "Lisa (QA Lead)",
                "deadline": "2025-10-05",
                "priority": "Medium"
            },
            {
                "task": "Implement OAuth 2.0 integration",
                "owner": "Sarah (Tech Lead)",
                "deadline": "2025-10-10",
                "priority": "High"
            },
            {
                "task": "Implement JWT token system",
                "owner": "Sarah (Tech Lead)",
                "deadline": "2025-10-12",
                "priority": "High"
            },
            {
                "task": "Create user interface components",
                "owner": "Mike (Designer)",
                "deadline": "2025-10-15",
                "priority": "Medium"
            },
            {
                "task": "Security audit and testing",
                "owner": "Lisa (QA Lead)",
                "deadline": "2025-10-20",
                "priority": "High"
            },
            {
                "task": "Data migration from old system",
                "owner": "Sarah (Tech Lead)",
                "deadline": "2025-10-22",
                "priority": "Medium"
            },
            {
                "task": "Production deployment",
                "owner": "Sarah (Tech Lead)",
                "deadline": "2025-10-24",
                "priority": "High"
            }
        ],
        "requirements": {
            "functional": [
                "OAuth 2.0 authentication with Google, GitHub, and email/password",
                "JWT token-based session management",
                "Multi-factor authentication support",
                "User profile management",
                "Password reset functionality",
                "Account lockout and rate limiting",
                "Clean, brand-consistent UI"
            ],
            "technical": [
                "Scalable and secure architecture",
                "Comprehensive testing (unit, integration, security)",
                "API documentation",
                "Staging environment setup",
                "Data migration capabilities",
                "Security audit compliance"
            ]
        },
        "timeline": {
            "week_1": "Design and planning phase",
            "week_2": "Core authentication implementation",
            "week_3": "UI development and testing",
            "week_4": "Security audit, migration, and deployment"
        },
        "resources": {
            "team_members": ["Sarah (Tech Lead)", "Mike (Designer)", "Lisa (QA Lead)"],
            "tools": ["Additional security tools", "Staging environment", "Testing frameworks"],
            "budget": "Approved for additional security tools"
        },
        "risks": [
            "Timeline pressure for Q4 release",
            "Security vulnerabilities in new system",
            "Data migration complexity",
            "Integration challenges with existing systems"
        ],
        "next_steps": [
            "Finalize design mockups",
            "Set up development environment",
            "Begin OAuth 2.0 implementation",
            "Create comprehensive test plan"
        ]
    }
    
    # Demo JIRA Tickets
    demo_tickets = [
        {
            "fields": {
                "project": {"key": "AUTH"},
                "summary": "Design Authentication System Architecture",
                "description": "Design the overall architecture for the new authentication system including OAuth 2.0, JWT tokens, and multi-factor authentication components.",
                "issuetype": {"name": "Epic"},
                "priority": {"name": "High"},
                "customfield_10002": 8,
                "components": [{"name": "Backend"}],
                "labels": ["architecture", "authentication", "oauth"]
            }
        },
        {
            "fields": {
                "project": {"key": "AUTH"},
                "summary": "Implement OAuth 2.0 Integration",
                "description": "Implement OAuth 2.0 integration for Google and GitHub authentication providers.",
                "issuetype": {"name": "Story"},
                "priority": {"name": "High"},
                "customfield_10002": 5,
                "components": [{"name": "Backend"}],
                "labels": ["oauth", "authentication", "integration"]
            }
        },
        {
            "fields": {
                "project": {"key": "AUTH"},
                "summary": "Create JWT Token Management System",
                "description": "Implement JWT token generation, validation, and refresh functionality.",
                "issuetype": {"name": "Story"},
                "priority": {"name": "High"},
                "customfield_10002": 5,
                "components": [{"name": "Backend"}],
                "labels": ["jwt", "tokens", "security"]
            }
        },
        {
            "fields": {
                "project": {"key": "AUTH"},
                "summary": "Design User Authentication UI",
                "description": "Create clean, brand-consistent login page, password reset flow, and user profile management interface.",
                "issuetype": {"name": "Story"},
                "priority": {"name": "Medium"},
                "customfield_10002": 3,
                "components": [{"name": "Frontend"}],
                "labels": ["ui", "design", "authentication"]
            }
        },
        {
            "fields": {
                "project": {"key": "AUTH"},
                "summary": "Implement Security Testing Suite",
                "description": "Create comprehensive security testing including unit tests, integration tests, and security audit procedures.",
                "issuetype": {"name": "Story"},
                "priority": {"name": "High"},
                "customfield_10002": 5,
                "components": [{"name": "Testing"}],
                "labels": ["security", "testing", "audit"]
            }
        }
    ]
    
    # Demo Code Files
    demo_auth_service = '''"""
Authentication Service Module
Handles OAuth 2.0, JWT tokens, and user authentication
"""

import jwt
import requests
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
from dataclasses import dataclass

@dataclass
class User:
    id: str
    email: str
    name: str
    provider: str
    created_at: datetime

class AuthService:
    def __init__(self, secret_key: str):
        self.secret_key = secret_key
        self.google_client_id = None
        self.github_client_id = None
    
    def generate_jwt_token(self, user: User) -> str:
        """Generate JWT token for authenticated user"""
        payload = {
            'user_id': user.id,
            'email': user.email,
            'exp': datetime.utcnow() + timedelta(hours=24),
            'iat': datetime.utcnow()
        }
        return jwt.encode(payload, self.secret_key, algorithm='HS256')
    
    def verify_jwt_token(self, token: str) -> Optional[Dict[str, Any]]:
        """Verify and decode JWT token"""
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=['HS256'])
            return payload
        except jwt.ExpiredSignatureError:
            return None
        except jwt.InvalidTokenError:
            return None
    
    def authenticate_with_google(self, auth_code: str) -> Optional[User]:
        """Authenticate user with Google OAuth"""
        # Implementation would go here
        pass
    
    def authenticate_with_github(self, auth_code: str) -> Optional[User]:
        """Authenticate user with GitHub OAuth"""
        # Implementation would go here
        pass
    
    def authenticate_with_email(self, email: str, password: str) -> Optional[User]:
        """Authenticate user with email/password"""
        # Implementation would go here
        pass
'''
    
    demo_requirements = '''fastapi==0.104.1
uvicorn==0.24.0
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
python-multipart==0.0.6
requests==2.31.0
python-dotenv==1.0.0
pytest==7.4.3
pytest-asyncio==0.21.1
'''
    
    # Demo Technical Specifications
    demo_specs = '''# Technical Specifications: User Authentication System

## Overview
This document outlines the technical specifications for the new user authentication system that supports OAuth 2.0, JWT tokens, and multi-factor authentication.

## Architecture

### System Components
- **Authentication Service**: Core service handling OAuth 2.0 and JWT tokens
- **User Management**: User profile and account management
- **Security Layer**: Rate limiting, account lockout, and security auditing
- **Frontend Components**: Login, registration, and profile management UI

### Technology Stack
- **Backend**: Python/FastAPI
- **Authentication**: OAuth 2.0, JWT tokens
- **Database**: PostgreSQL (for user data)
- **Frontend**: React/TypeScript
- **Testing**: pytest, security testing tools

## API Endpoints

### Authentication
- `POST /auth/login` - User login
- `POST /auth/logout` - User logout
- `POST /auth/refresh` - Refresh JWT token
- `GET /auth/google` - Google OAuth callback
- `GET /auth/github` - GitHub OAuth callback

### User Management
- `GET /user/profile` - Get user profile
- `PUT /user/profile` - Update user profile
- `POST /user/reset-password` - Password reset request
- `POST /user/change-password` - Change password

## Security Features

### Authentication Methods
1. **OAuth 2.0 Providers**
   - Google OAuth
   - GitHub OAuth
   - Email/Password authentication

2. **JWT Token Management**
   - Token generation with 24-hour expiration
   - Token refresh mechanism
   - Secure token storage

3. **Security Measures**
   - Rate limiting (5 attempts per minute)
   - Account lockout after 5 failed attempts
   - Password strength requirements
   - Secure password hashing (bcrypt)

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    id UUID PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(255) NOT NULL,
    provider VARCHAR(50) NOT NULL,
    provider_id VARCHAR(255),
    password_hash VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE
);
```

## Testing Strategy

### Unit Tests
- Authentication service methods
- JWT token generation/validation
- User management functions

### Integration Tests
- OAuth provider integration
- Database operations
- API endpoint testing

### Security Tests
- Authentication bypass attempts
- Token manipulation tests
- Rate limiting verification
- SQL injection prevention

## Deployment

### Environment Setup
1. **Development**
   - Local PostgreSQL database
   - Mock OAuth providers for testing

2. **Staging**
   - Production-like environment
   - Real OAuth provider testing
   - Security audit testing

3. **Production**
   - High availability setup
   - SSL/TLS encryption
   - Monitoring and logging

## Monitoring and Logging

### Metrics
- Authentication success/failure rates
- Response times
- Error rates
- Security events

### Logging
- Authentication attempts
- Security violations
- System errors
- Performance metrics

## Migration Plan

### Data Migration
1. Export existing user data
2. Transform data to new schema
3. Import to new system
4. Verify data integrity
5. Update user passwords (force reset)

### Rollback Plan
- Maintain old system during transition
- Database backup before migration
- Quick rollback procedures
- User communication plan

## Timeline

- **Week 1**: Architecture design and environment setup
- **Week 2**: Core authentication implementation
- **Week 3**: UI development and testing
- **Week 4**: Security audit, migration, and deployment

## Risk Mitigation

### Technical Risks
- **OAuth Integration Complexity**: Use proven libraries and extensive testing
- **Security Vulnerabilities**: Regular security audits and penetration testing
- **Performance Issues**: Load testing and optimization

### Project Risks
- **Timeline Pressure**: Prioritize core features, defer nice-to-haves
- **Team Coordination**: Daily standups and clear communication
- **Stakeholder Expectations**: Regular progress updates and demos
'''
    
    # Write demo files
    with open("outputs/plans/plan.json", "w") as f:
        json.dump(demo_plan, f, indent=2)
    
    with open("outputs/tickets/jira_tickets.json", "w") as f:
        json.dump(demo_tickets, f, indent=2)
    
    with open("outputs/code/auth_service.py", "w") as f:
        f.write(demo_auth_service)
    
    with open("outputs/code/requirements.txt", "w") as f:
        f.write(demo_requirements)
    
    with open("outputs/specs/technical_specifications.md", "w") as f:
        f.write(demo_specs)
    
    print("✅ Demo outputs created successfully!")
    print("\n📁 Generated files:")
    print("  - outputs/plans/plan.json")
    print("  - outputs/tickets/jira_tickets.json")
    print("  - outputs/code/auth_service.py")
    print("  - outputs/code/requirements.txt")
    print("  - outputs/specs/technical_specifications.md")

def main():
    """Main demo function"""
    print("🚀 Demo: Meeting → Jira → Code → Specs Agent Workflow")
    print("=" * 60)
    print("This demo shows what the CrewAI workflow would generate")
    print("without requiring an API key.")
    print("=" * 60)
    
    create_demo_outputs()
    
    print("\n🎯 This demonstrates the complete pipeline:")
    print("1. 📋 Meeting notes → Structured project plan")
    print("2. 🎫 Project plan → JIRA tickets")
    print("3. 💻 JIRA tickets → Python code implementation")
    print("4. 📖 Code → Technical specifications")
    
    print("\n💡 To run the actual AI-powered workflow:")
    print("1. Get a free API key from:")
    print("   - Google Gemini: https://aistudio.google.com/")
    print("   - OpenAI: https://platform.openai.com/api-keys")
    print("   - Anthropic: https://console.anthropic.com/")
    print("2. Set the environment variable:")
    print("   $env:GEMINI_API_KEY='your_key_here'")
    print("3. Run: uv run python src/main.py")

if __name__ == "__main__":
    main()
