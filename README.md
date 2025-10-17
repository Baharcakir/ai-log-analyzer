LLM Log Analyzer
*A lightweight FastAPI microservice that uses a Hugging Face LLM to summarize system logs, PDFs, and DOCX files.
*Containerized with Docker for fast deployment and easy cloud hosting.

Features
*Upload .log, .txt, .pdf, or .docx files.
*Extracts text from uploaded files automatically.
*Summarizes and diagnoses log issues using Hugging Face facebook/bart-large-cnn.
*Simple web UI for quick file analysis.
*Fully Dockerized for portability and cloud deployment.

Tech Stack
Layer	                Tool/Library	    
Backend	                FastAPI	           
Templates/UI	        Jinja2	
AI / NLP	            Hugging Face Inference API	
File Processing	        PyPDF2, python-docx	
DevOps / Deployment	    Docker	
Environment	            python-dotenv	
Project Structure
llm-log-analyzer/
│
├── main.py                 
├── templates/
│   └── index.html          
├── requirements.txt        
├── Dockerfile            
└── .env                    # Hugging Face API key

Setup & Run Locally
*Clone the repo:
git clone <repo-url>
cd llm-log-analyzer
*Install dependencies:
pip install -r requirements.txt
*Create a .env file with your Hugging Face API token:
HF_TOKEN=your_huggingface_token
*Run the app locally:
uvicorn main:app --reload
*Open your browser and visit:
http://127.0.0.1:8000

🐳 Docker Setup
*Build the Docker image:
docker build -t llm-log-analyzer .
*Run the container:
docker run -p 8000:8000 --env-file .env llm-log-analyzer
*Visit the app in your browser:
http://localhost:8000

Supported File Types
.log → Plain system logs
.txt → Text files
.pdf → PDF documents
.docx → Microsoft Word files

Usage
-Open the web interface.
-Upload a file (log, PDF, or DOCX).
-Click Analyze File.
-View AI-generated summary below the form.