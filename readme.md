# 📚 KnowFlow AI

### AI-Powered Multi-Document Knowledge Assistant

KnowFlow AI is a **Retrieval-Augmented Generation (RAG)** application that allows users to upload multiple PDF documents and ask natural-language questions about their content.

The system processes the uploaded documents, converts their content into vector embeddings, retrieves the most relevant information using **FAISS semantic search**, and uses **Google Gemini** to generate context-aware answers grounded in the uploaded documents.

---

## ✨ Features

- 📄 Upload and process multiple PDF documents
- 🔍 Semantic document search using FAISS
- 🧠 Retrieval-Augmented Generation (RAG)
- 🤖 AI-powered answers using Google Gemini
- 📚 Multi-document question answering
- 🔗 Source and page references for retrieved information
- 💬 Persistent chat history during the session
- 🧹 Clear conversation without removing documents
- 🗑️ Reset uploaded documents and knowledge base
- 🌙 Light and Dark themes
- 📊 Document, page, and chunk statistics
- ⚡ Avoids unnecessary document reprocessing using file fingerprints
- 📱 Responsive Streamlit interface

---

## 🧠 How It Works

```text
PDF Documents
      │
      ▼
Document Loader
      │
      ▼
Text Extraction
      │
      ▼
Text Chunking
      │
      ▼
Gemini Embeddings
      │
      ▼
FAISS Vector Store
      │
      ▼
Semantic Retrieval
      │
      ▼
Relevant Document Chunks
      │
      ▼
Google Gemini
      │
      ▼
Grounded Answer + Sources
```

KnowFlow AI follows a **Retrieval-Augmented Generation pipeline** rather than sending entire documents directly to the language model.

When a user asks a question, the system retrieves the most relevant document chunks from the FAISS vector database and provides them as context to Gemini for answer generation.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Web application interface |
| LangChain | Document and RAG pipeline utilities |
| Google Gemini | Answer generation |
| Gemini Embeddings | Semantic text embeddings |
| FAISS | Vector similarity search |
| PyPDF | PDF text extraction |
| python-dotenv | Environment variable management |
| HTML / CSS | Custom UI and theme styling |

---

## 📁 Project Structure

```text
Multi-Document-AI-Knowledge-Assistant/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── assets/
│   ├── css/
│   │   ├── light.css
│   │   └── dark.css
│   ├── icons/
│   └── images/
│
├── components/
│   ├── __init__.py
│   ├── chat.py
│   ├── footer.py
│   ├── header.py
│   ├── sidebar.py
│   ├── theme.py
│   └── uploader.py
│
├── utils/
│   ├── __init__.py
│   ├── embeddings.py
│   ├── loader.py
│   ├── rag.py
│   ├── retriever.py
│   └── splitter.py
│
├── data/
├── faiss_index/
└── temp/
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd Multi-Document-AI-Knowledge-Assistant
```

---

### 2. Create a Virtual Environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure the Gemini API Key

Create a `.env` file in the project root:

```text
.env
```

Add your API key:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

> **Important:** Never commit your `.env` file or API key to GitHub.

---

### 5. Run the Application

```bash
python -m streamlit run app.py
```

Streamlit will start the application and provide a local URL in the terminal.

---

## 💡 Usage

1. Launch KnowFlow AI.
2. Upload one or more PDF documents from the sidebar.
3. Wait for the documents to be processed and indexed.
4. Ask questions using the chat interface.
5. KnowFlow AI retrieves relevant sections from the uploaded documents.
6. Gemini generates an answer based on the retrieved context.
7. Expand **Sources** to inspect the documents and pages used for retrieval.

---

## 🔍 RAG Pipeline

### Document Loading

Uploaded PDFs are converted into LangChain document objects while retaining metadata such as the original filename and page information.

### Text Chunking

Extracted document content is divided into smaller overlapping chunks to improve retrieval quality.

### Embeddings

Each chunk is converted into a semantic vector representation using a Gemini embedding model.

### Vector Search

The embeddings are stored in a **FAISS vector store**, allowing similarity search between the user's question and document content.

### Retrieval

When a question is submitted, the most relevant document chunks are retrieved from FAISS.

### Answer Generation

The retrieved context and user question are passed to **Google Gemini**, which generates an answer grounded in the uploaded documents.

---

## 🎯 Example

After uploading documents such as:

```text
Resume.pdf
Project_Report.pdf
Research_Paper.pdf
```

You can ask:

```text
What projects are mentioned in my resume?
```

```text
Summarize the methodology used in the project report.
```

```text
What are the main findings of the research paper?
```

KnowFlow AI searches across the uploaded documents and generates an answer using the most relevant retrieved context.

---

## 🔐 Security

Sensitive information such as API keys should be stored in environment variables.

The following files and directories should not be committed:

```gitignore
.env
.env.*
venv/
.venv/
__pycache__/
temp/
data/
faiss_index/
```

If an API key is accidentally committed to GitHub, revoke or rotate the key immediately.

---

## 🔮 Future Improvements

Potential improvements include:

- Support for DOCX and TXT documents
- Conversation-aware retrieval
- Streaming AI responses
- Persistent vector databases
- Document-specific filtering
- Hybrid keyword + semantic retrieval
- Improved source citations
- Cloud deployment
- User authentication
- OCR support for scanned PDFs

---

## 🎓 Project Purpose

KnowFlow AI was developed as a practical implementation of modern **Generative AI and Retrieval-Augmented Generation concepts**, combining document processing, vector embeddings, semantic retrieval, and Large Language Models into an interactive knowledge assistant.

---

## 👨‍💻 Author

**Vignesh P V**

Computer Science (Artificial Intelligence) Graduate

Areas of Interest:

- Artificial Intelligence
- Machine Learning
- Computer Vision
- Generative AI
- Retrieval-Augmented Generation

---

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐.
