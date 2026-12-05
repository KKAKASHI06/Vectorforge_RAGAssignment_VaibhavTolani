# VectorForge – CampusHelp AI

CampusHelp AI is an AI-powered campus handbook assistant developed using Retrieval-Augmented Generation (RAG). It allows students to ask questions about the NITK campus handbook and receive answers based on the information available in the document.

The project explores different retrieval techniques and demonstrates how combining document retrieval with a Large Language Model (LLM) can improve the relevance and reliability of generated answers.

## 1. Project Overview

The main objective of VectorForge is to develop a question-answering system that retrieves relevant information from a campus handbook before generating a response using an LLM.

The application implements three retrieval approaches: Keyword Search, Semantic Search and Hybrid Search. It also provides a No RAG mode, which generates responses without retrieving information from the handbook. This allows us to compare answers generated using the LLM's general knowledge with answers grounded in retrieved documents.

## 2. Technology Stack

The project is developed using Python 3.11. PyPDFLoader is used for loading the campus handbook, and RecursiveCharacterTextSplitter is used for splitting the document into smaller chunks.

The all-MiniLM-L6-v2 embedding model converts text chunks into vector representations, which are stored in ChromaDB. BM25 is used for keyword-based retrieval, while Reciprocal Rank Fusion (RRF) combines keyword and semantic search results.

FastAPI is used to develop the backend, and Streamlit provides the interactive frontend. Google Gemini is integrated as the language model for generating answers. Swagger UI is used for testing and verifying the backend API.

## 3. Project Architecture

The application follows the three main stages of a RAG pipeline: Indexing, Retrieval and Generation.

### Indexing

The campus handbook PDF is first loaded and divided into smaller text chunks using RecursiveCharacterTextSplitter. A chunk size of 500 characters and an overlap of 50 characters are used to preserve context between neighbouring chunks.

Each chunk is assigned a unique chunk ID. The MiniLM embedding model generates embeddings for the chunks, which are stored in ChromaDB. The document chunks are also used to prepare a BM25 index for keyword-based retrieval.

### Retrieval

When a user submits a question, the selected retrieval method searches for relevant chunks from the indexed handbook.

Keyword Search uses BM25 to identify chunks based on keyword relevance. Semantic Search uses vector similarity to find chunks that are contextually related to the question, even when the wording differs.

Hybrid Search combines the results of both methods using Reciprocal Rank Fusion (RRF), utilising the strengths of keyword-based and semantic retrieval.

### Generation

The retrieved chunks are passed to the Gemini LLM along with the user's question. The model is instructed to generate an answer using only the provided context and cite the chunk IDs used.

When the required information cannot be found in the retrieved context, the application returns a predefined refusal message instead of generating an unsupported answer.

## 4. Project Files

The project is organised into separate files for retrieval, backend processing and the frontend interface.

The `retriever.py` file contains document loading, chunking, embedding and the keyword, semantic and hybrid retrieval functions. The `backend.py` file implements the FastAPI application and connects the retrieval system with the Gemini LLM. The `app.py` file contains the Streamlit frontend through which users interact with CampusHelp AI.

The `requirements.txt` file contains the Python dependencies required to run the project, while `campus_handbook.pdf` is the source document used by the RAG system. The `chroma_db` directory stores the persistent vector database.

The project also includes `retrieval_comparison.md` and `Retrieval_Comparison_Table.pdf`, which document the retrieval experiments. The `lab_log.md` file contains the experimental observations and research paper takeaways. The screenshots and videos are also uploaded as demonstration of the assignment.

## 5. Setup and Installation

### Prerequisites

Python 3.11, a suitable Python environment manager and a Google Gemini API key are required to run the application.

### Creating a Virtual Environment

A virtual environment can be created using Python's built-in venv module or Conda.

For Python venv users, open a terminal in the project directory.

On Windows, run `py -3.11 -m venv .venv` followed by `.venv\Scripts\activate`.

On macOS or Linux, run `python3.11 -m venv .venv` followed by `source .venv/bin/activate`.

Alternatively, users of Anaconda or Miniconda can create and activate an environment by running `conda create -n vectorforge python=3.11 -y` followed by `conda activate vectorforge`.

### Installing Dependencies

After activating the environment, navigate to the project directory and install the required packages by running `pip install -r requirements.txt`.

### Configuring the API Key

Create a `.env` file in the project directory and add your Gemini API key in the following format:

`GEMINI_API_KEY=your_api_key_here`

Replace the placeholder with your actual API key. The application uses python-dotenv to load the key from this file. Keep the `.env` file private and never upload API keys to GitHub or share them publicly.

### Preparing the Vector Database

Make sure the existing `chroma_db` directory containing the indexed campus handbook is present in the project directory. The retriever uses this persistent database to perform semantic searches.

## 6. Running the Application

The backend and frontend must be started in separate terminals while using the same Python environment.

First, start the FastAPI backend by running `uvicorn backend:app --reload` in the project directory.

The backend will be available at `http://127.0.0.1:8000`. The interactive Swagger API documentation can be accessed at `http://127.0.0.1:8000/docs`.

Next, open a second terminal, activate the same Python environment and start the Streamlit frontend by running `streamlit run app.py`.

The CampusHelp AI interface will open in the browser, allowing users to select a search mode and submit questions about the campus handbook.

## 7. Available Search Modes

CampusHelp AI provides four modes of operation.

**No RAG** generates an answer directly using the LLM without retrieving information from the handbook.

**Keyword Search** retrieves relevant document chunks using BM25 based on keyword matches.

**Semantic Search** retrieves chunks using vector similarity, allowing the system to identify information related to the meaning of a question.

**Hybrid Search** combines keyword and semantic retrieval using RRF to produce a more comprehensive set of relevant results.

For RAG-based responses, users can expand the retrieved sources section in the frontend to inspect the chunks used to generate an answer.

## 8. API Usage

The backend exposes a POST endpoint at `/ask`, which accepts a question and the selected search mode.

The request contains two fields: `query`, which holds the user's question, and `search_mode`, which specifies the retrieval method.

The supported search modes are `none`, `keyword`, `semantic` and `hybrid`.

The API returns the generated answer along with the retrieved source chunks and their corresponding chunk IDs.

## 9. Experiments and Documentation

The project includes experiments comparing Keyword, Semantic and Hybrid retrieval across four different types of questions. The results and observations are documented in `retrieval_comparison.md`, with a separately formatted version available in `Retrieval_Comparison_Table.pdf`.

The videos and screenshots are also uploaded as demonstration.

The `lab_log.md` file documents the comparison between No RAG and RAG, the retrieval experiment observations, the handling of unanswerable questions and three takeaways from the required research paper by Gao et al.

For viewing the videos , click on this link : https://drive.google.com/drive/folders/1wzYTTX_pYtF5zVHW2FYxJ_EG2NESt5kE?usp=sharing

