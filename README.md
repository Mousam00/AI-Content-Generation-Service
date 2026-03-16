# AI Content Generation Service

A backend microservice that generates platform-specific social media content using Large Language Models (LLMs).

## Features

- FastAPI REST API for AI-powered content generation
- Prompt templating system for platform-specific outputs
- SHA256-based caching to prevent duplicate LLM calls
- SQLite persistence with SQLAlchemy
- Content history tracking and analytics endpoints

## Architecture

Client → FastAPI → Prompt Engine → Cache Layer → LLM Service → Database

## Tech Stack

- Python
- FastAPI
- OpenAI API
- SQLAlchemy
- SQLite

## API Endpoints

POST /generate  
Generate AI content for a specific platform and tone.

GET /history  
Retrieve previously generated content.

GET /stats  
View service usage statistics.

## Example Request

{
  "text": "We launched a new AI tool for startups",
  "platform": "linkedin",
  "tone": "marketing"
}

## Example Output

{
  "generated_text": "Excited to announce the launch of our new AI tool designed to help startups scale faster...",
  "from_cache": false
}
