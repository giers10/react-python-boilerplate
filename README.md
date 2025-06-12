# react-python-boilerplate

**Author:** Unknown

> ⚠️ **This README.md has been automatically generated using AI and might contain hallucinations or inaccuracies. Please proceed with caution!**

# react-python-boilerplate

**Author:** Unknown

A fullstack boilerplate project combining Python (FastAPI) and React.

## Features
- Backend: FastAPI with SQLite database
- Frontend: Vite + React + Axios

## Usage

### Setup
1. Clone the repository.
2. Navigate to the project directory.
3. Create a virtual environment for the backend:
   ```bash
   cd react-python-boilerplate/backend && python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt
   
4. Start the backend server:
   ```bash
   uvicorn main:app --reload
   

5. Navigate to the frontend directory and start the Vite development server:
   ```bash
   cd ../frontend && npm run dev
   

6. Open your browser and visit `http://localhost:5173` to see the application.

## License
This project is licensed under the MIT License.