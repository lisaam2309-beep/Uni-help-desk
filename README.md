# University Help Desk (RAG chatbot)

Answers questions only from university policy documents.
Built with Streamlit, FAISS, sentence-transformers and Groq.

## Deploy on Streamlit Cloud
1. Push this folder to GitHub (private if the policies are not public).
2. Create a new app on Streamlit Cloud with app.py as the main file.
3. In the app's Secrets, add: GROQ_API_KEY = "your-key"

## Update the documents
Rebuild index.faiss and chunks.json in Colab and replace the files in vector_store/.
