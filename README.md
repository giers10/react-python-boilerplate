# react-python-boilerplate

**Author:** Victor Giers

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
   ```
   cd react-python-boilerplate
   ```
3. Run the script:
   ```
   python create_boilerplate.py
   ```
4. Create a virtual environment and install dependencies for the backend:  
   ```
   cd fullstack-app/backend && python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt
   ```
6. Start the backend server:  
   ```
   uvicorn main:app --reload
   ```

6. Navigate to the frontend directory and start the Vite development server:  
   ```
   cd ../frontend && npm run dev
   ```

7. Open your browser and visit `http://localhost:5173` to see the application.

## License
This project is licensed under the MIT License.