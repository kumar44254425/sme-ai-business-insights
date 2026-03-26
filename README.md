# 🚀 SME AI Business Insights Assistant

An AI-powered **Retrieval-Augmented Generation (RAG)** application that analyzes SME financial data and provides intelligent business insights using **ChromaDB, Sentence Transformers, Ollama (phi3), and Streamlit**.

---

## 📊 Features

* 🔍 Semantic search over financial data using vector embeddings
* 🧠 AI-powered answers using local LLM (**phi3 via Ollama**)
* 📈 Business insights from structured CSV data
* ⚡ Fast retrieval with **ChromaDB**
* 🌐 Interactive web UI using **Streamlit**
* 🔒 Fully local (no API cost, privacy-friendly)

---

## 🛠️ Tech Stack

* **Frontend:** Streamlit
* **Backend:** Python
* **Vector Database:** ChromaDB
* **Embeddings:** Sentence Transformers (`all-MiniLM-L6-v2`)
* **LLM:** Ollama (`phi3`)
* **Data Processing:** Pandas

---

## 📂 Project Structure

```
sme_ai_agent/
│
├── src/
│   ├── app_streamlit.py     # Streamlit UI
│   ├── rag_agent.py         # RAG pipeline logic
│   ├── ingest_chroma.py     # Data ingestion into ChromaDB
│   └── data_prep.py         # Data preprocessing
│
├── data/
│   └── sme_finance.csv      # Input dataset
│
├── chroma_store/            # Vector DB (auto-generated, ignored in Git)
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/sme-ai-assistant.git
cd sme-ai-assistant
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Install & Run Ollama

Download Ollama: https://ollama.com

Run lightweight model (recommended for low RAM systems):

```bash
ollama run phi3
```

---

### 5️⃣ Ingest Data into Vector DB

```bash
python src/ingest_chroma.py
```

---

### 6️⃣ Run Application

```bash
python -m streamlit run src/app_streamlit.py
```

---

### 7️⃣ Open in Browser

```
http://localhost:8501
```

---

## 🧪 Example Queries

* What is revenue in Jan-23?
* Which month has highest sales?
* Compare revenue between Jan-23 and Mar-23
* Give business insights for Q1

---

## 🧠 How It Works

1. 📥 CSV data is embedded and stored in **ChromaDB**
2. 🔎 User query is converted into embeddings
3. 📊 Relevant financial records are retrieved
4. 🤖 Context is passed to **phi3 (LLM via Ollama)**
5. 💡 AI generates accurate business insights

---

## 📸 Screenshots

*Add your Streamlit UI screenshots here*

---

## 🚀 Future Improvements

* 📊 Add interactive charts & dashboards
* 📁 Support user-uploaded datasets
* 💬 Maintain chat history
* ☁️ Deploy to cloud (Streamlit Cloud / Render)
* 📈 Add forecasting & analytics

---

## 👨‍💻 Author

**Kumar Gosukula**
💻 AI/ML & Full Stack Developer
🚀 Passionate about building real-world AI systems

---

## ⭐ Acknowledgements

* LangChain
* Ollama
* HuggingFace
* ChromaDB
* Streamlit

---

## 📌 License

This project is for educational and demonstration purposes.
