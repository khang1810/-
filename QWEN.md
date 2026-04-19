# Key Ward HUB — AI Assistant Project

## Project Overview

This is a full-stack AI assistant application called "Key Ward HUB" that combines a Python backend with a Next.js frontend. The application uses CopilotKit and LangGraph to provide guided wizard functionality for helping users copy, create, and edit Apache Superset dashboards through step-by-step visual wizards.

### Architecture
- **Backend**: FastAPI + LangGraph + CopilotKit (Python)
- **Frontend**: Next.js 16 + React 19 + TypeScript + Tailwind CSS
- **AI Framework**: LangGraph for stateful agent workflows with CopilotKit integration

## Directory Structure

```
copilotkit/
├── backend/                 # Python FastAPI backend
│   ├── main.py             # FastAPI application entry point
│   ├── requirements.txt    # Python dependencies
│   └── graph/              # LangGraph implementation
│       ├── flow.py         # Graph workflow definition
│       ├── nodes.py        # Graph node implementations
│       ├── state.py        # Graph state definition
│       └── tools/          # Custom tools for the agent
├── frontend/               # Next.js React frontend
│   ├── app/                # Next.js App Router structure
│   │   ├── page.tsx        # Main page component
│   │   ├── layout.tsx      # Root layout
│   │   └── api/            # API routes (if any)
│   ├── package.json        # Frontend dependencies and scripts
│   ├── next.config.ts      # Next.js configuration
│   ├── tsconfig.json       # TypeScript configuration
│   ├── AGENTS.md           # Agent-specific rules and guidelines
│   └── CLAUDE.md           # References AGENTS.md
└── .venv/                  # Python virtual environment
```

## Backend Details

### Technologies
- **FastAPI** (v0.111.0+): Modern Python web framework
- **LangGraph** (v0.2.0+): Stateful, multi-actor workflows built on LangChain
- **CopilotKit** (v0.1.26+): Framework for building AI-powered user interfaces
- **LangChain Anthropic**: Integration with Anthropic's Claude models

### Current Implementation
The backend implements a simple LangGraph workflow with two nodes:
1. **detect_intent**: Determines user intent from input
2. **analyze_error**: Handles error analysis functionality

The graph supports conditional routing based on detected intent, with "analyze_error" being the primary supported intent currently.

### Backend Endpoints
- **Health Check**: `GET http://localhost:8000/health`
- **CopilotKit Gateway**: `http://localhost:8000/copilotkit` (WebSocket/HTTP endpoint for frontend connection)

## Frontend Details

### Technologies
- **Next.js** (v16.2.4): React framework with App Router
- **React** (v19.2.4): UI library
- **TypeScript**: Static typing
- **Tailwind CSS**: Utility-first CSS framework
- **CopilotKit React**: Frontend components for AI integration

### Dependencies
- `@copilotkit/react-core`: Core CopilotKit functionality
- `@copilotkit/react-ui`: Pre-built UI components
- `@copilotkit/runtime`: Runtime support

## Development Setup

### Prerequisites
- Python 3.8+
- Node.js 18+
- npm/yarn/pnpm

### Backend Setup
```bash
# Navigate to backend directory
cd backend

# Install Python dependencies
pip install -r requirements.txt

# Start development server
uvicorn main:app --reload --port 8000
```

### Frontend Setup
```bash
# Navigate to frontend directory
cd frontend

# Install Node.js dependencies
npm install

# Start development server
npm run dev
```

### Running the Full Application
1. Start the backend server on port 8000
2. Start the frontend development server on port 3000
3. Open `http://localhost:3000` in your browser

The frontend will automatically connect to the backend CopilotKit endpoint at `http://localhost:8000/copilotkit`.

## Building and Deployment

### Backend
- Production deployment should use a proper ASGI server (e.g., uvicorn with Gunicorn)
- Environment variables should be managed via `.env` files or system environment

### Frontend
```bash
# Build for production
npm run build

# Start production server
npm run start
```

- Can be deployed to Vercel (recommended for Next.js applications)
- Static assets are optimized automatically by Next.js

## Development Conventions

### Backend
- Follow FastAPI best practices for route organization
- Use Pydantic models for request/response validation
- Implement proper logging with structured format
- LangGraph nodes should be pure functions that operate on GraphState

### Frontend
- Use Next.js App Router conventions
- Leverage TypeScript for type safety
- Follow Tailwind CSS utility-first approach
- Utilize CopilotKit React components for AI interactions

### Important Notes
- The Next.js version used (16.2.4) may have breaking changes from standard documentation
- Refer to `node_modules/next/dist/docs/` for version-specific guidance
- CORS is configured to allow all origins in development (should be restricted in production)

## Testing
Currently, no explicit test setup is configured. Tests should be added following:
- **Backend**: pytest with FastAPI test client
- **Frontend**: Jest/Vitest with React Testing Library

## Next Steps for Development
1. Expand the LangGraph workflow with additional nodes for dashboard creation/editing
2. Implement proper tool functions in the `graph/tools` directory
3. Develop the frontend UI components to interact with the AI assistant
4. Add authentication and authorization if needed
5. Implement proper error handling and user feedback mechanisms
6. Add comprehensive testing coverage