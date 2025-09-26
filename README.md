# Meeting → Jira → Code → Specs Agent Workflow

A sophisticated CrewAI project where multiple AI agents collaborate in sequence to transform meeting notes into comprehensive technical deliverables.

## 🎯 Project Overview

This project implements a complete pipeline that takes raw meeting transcripts and automatically generates:
1. **Structured Project Plans** (JSON format)
2. **JIRA Tickets** (JSON/REST API compatible)
3. **Starter Code Implementation** (Python)
4. **Technical Specifications** (Markdown documentation)

## 🤖 Agent Architecture

### 1. Meeting Planner Agent
- **Input**: Raw meeting notes/transcript
- **Output**: Structured project plan with tasks, deadlines, and priorities
- **File**: `src/agents/planner_agent.py`

### 2. JIRA Agent
- **Input**: Structured project plan
- **Output**: JIRA tickets with JSON/REST API compatible payloads
- **File**: `src/agents/jira_agent.py`

### 3. Coder Agent
- **Input**: JIRA tickets
- **Output**: Complete Python starter code implementation
- **File**: `src/agents/coder_agent.py`

### 4. Specs Agent
- **Input**: Implemented code
- **Output**: Comprehensive technical specification document
- **File**: `src/agents/specs_agent.py`

## 🏗️ Project Structure

```
├── src/
│   ├── main.py                    # Main orchestration file
│   ├── agents/                    # Individual agent implementations
│   │   ├── planner_agent.py
│   │   ├── jira_agent.py
│   │   ├── coder_agent.py
│   │   └── specs_agent.py
│   └── tasks/                     # Task definitions
│       ├── meeting_to_plan.py
│       ├── plan_to_jira.py
│       ├── jira_to_code.py
│       └── code_to_specs.py
├── configs/
│   └── crew.yaml                  # CrewAI configuration
├── data/
│   └── meeting_notes.txt          # Input meeting notes
├── outputs/                       # Generated outputs
│   ├── plans/                     # Project plans (JSON)
│   ├── tickets/                   # JIRA tickets (JSON)
│   ├── code/                      # Implemented code
│   └── specs/                     # Technical specifications
├── .env                           # Environment variables
├── .gitignore                     # Git ignore rules
├── pyproject.toml                 # Project dependencies
└── README.md                      # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- UV package manager (recommended) or pip
- Gemini API key

### Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd meeting-to-specs-workflow
   ```

2. **Install dependencies**:
   ```bash
   # Using UV (recommended)
   uv sync
   
   # Or using pip
   pip install crewai[tools] python-dotenv
   ```

3. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env and add your GEMINI_API_KEY
   ```

4. **Add your meeting notes**:
   ```bash
   # Edit data/meeting_notes.txt with your meeting transcript
   nano data/meeting_notes.txt
   ```

5. **Run the workflow**:
   ```bash
   uv run python src/main.py
   ```

## ⚙️ Configuration

### Environment Variables

Create a `.env` file with the following variables:

```bash
# LLM Configuration
LLM_PROVIDER=google
LLM_MODEL=gemini-2.5-flash
GEMINI_API_KEY=your_gemini_api_key_here

# Project Configuration
PROJECT_NAME=Meeting to Specs Pipeline
DEBUG=true
```

### Meeting Notes Format

Place your meeting transcript in `data/meeting_notes.txt`. The format should include:
- Meeting date and attendees
- Discussion points and decisions
- Action items and deadlines
- Technical requirements

Example:
```
MEETING TRANSCRIPT - Product Development Planning Session
Date: September 26, 2025
Attendees: John (Product Manager), Sarah (Tech Lead), Mike (Designer), Lisa (QA Lead)

John: "We need to build a new user authentication system..."
Sarah: "I agree. We should implement OAuth 2.0 with JWT tokens..."
...
```

## 📊 Output Files

The workflow generates the following outputs:

### 1. Project Plan (`outputs/plans/plan.json`)
```json
{
  "project_overview": "Summary of the project",
  "key_decisions": ["List of decisions made"],
  "action_items": [
    {
      "task": "Task description",
      "owner": "Assigned person",
      "deadline": "2025-10-15",
      "priority": "High"
    }
  ],
  "requirements": "Technical and functional requirements",
  "timeline": "Project milestones and deadlines",
  "resources": "Required team members and tools",
  "risks": "Identified risks and mitigation strategies"
}
```

### 2. JIRA Tickets (`outputs/tickets/jira_tickets.json`)
```json
[
  {
    "fields": {
      "project": {"key": "PROJ"},
      "summary": "Ticket Title",
      "description": "Detailed description",
      "issuetype": {"name": "Story"},
      "priority": {"name": "High"},
      "customfield_10002": 5,
      "components": [{"name": "Backend"}],
      "labels": ["authentication", "security"]
    }
  }
]
```

### 3. Code Implementation (`outputs/code/`)
- Complete Python codebase
- Requirements.txt
- Unit tests
- Configuration files
- README with setup instructions

### 4. Technical Specifications (`outputs/specs/technical_specifications.md`)
- API documentation
- Architecture overview
- Database schema
- Deployment guide
- Testing strategy

## 🔄 Workflow Process

```
Meeting Notes → Planner Agent → Project Plan → JIRA Agent → JIRA Tickets → Coder Agent → Code → Specs Agent → Documentation
```

Each agent processes the output from the previous agent, creating a seamless pipeline from meeting notes to production-ready deliverables.

## 🛠️ Customization

### Adding New Agents
1. Create agent class in `src/agents/`
2. Create corresponding task in `src/tasks/`
3. Update `src/main.py` to include the new agent and task

### Modifying Output Formats
- Edit task files in `src/tasks/` to change expected outputs
- Update agent descriptions to modify behavior
- Adjust configuration in `configs/crew.yaml`

### Integrating with Real JIRA
- Replace JSON output with actual JIRA API calls
- Add authentication and project configuration
- Implement error handling for API failures

## 🧪 Testing

Run the workflow with sample data:

```bash
# Test with included sample meeting notes
uv run python src/main.py

# Check outputs
ls -la outputs/
```

## 📝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Troubleshooting

### Common Issues

**LLM Provider Error**:
```
Error: LLM Provider NOT provided
```
Solution: Ensure your `.env` file has the correct `GEMINI_API_KEY`

**Service Unavailable**:
```
VertexAIException: The service is currently unavailable
```
Solution: Wait for Gemini service to be available or try again later

**Import Errors**:
```
ModuleNotFoundError: No module named 'crewai'
```
Solution: Install dependencies with `uv sync` or `pip install crewai[tools]`

### Getting Help

- Check the [CrewAI documentation](https://docs.crewai.com)
- Review the [Gemini API documentation](https://ai.google.dev/docs)
- Open an issue for bugs or feature requests

## 🎯 Future Enhancements

- [ ] Real JIRA API integration
- [ ] Support for multiple programming languages
- [ ] Web interface for meeting note input
- [ ] Integration with project management tools
- [ ] Automated testing and CI/CD pipeline
- [ ] Docker containerization
- [ ] Multi-language support for meeting notes

---

**Built with ❤️ using CrewAI and Gemini**
