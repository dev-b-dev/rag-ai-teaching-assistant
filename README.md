# rag-ai-teaching-assistant
# RAG-Based AI Teaching Assistant

A Retrieval-Augmented Generation (RAG) based teaching assistant for Data Science course content. It chunks course material, generates vector embeddings, and retrieves relevant context to give grounded, source-backed answers instead of static FAQs.

## Features
- Context-grounded answers to student questions using RAG
- Semantic search over video transcripts using embedding similarity
- Timestamp-based retrieval that maps a query to the matching video segment

## Tech Stack
Python, LangChain, Embeddings, Vector Search, LLM, Whisper

## How it works
1. `video_to_mp3.py` converts course videos to audio
2. `speech_to_txt.py` / `mp3_to_json.py` transcribe audio into timestamped chunks
3. `read_chunk.py` generates embeddings and stores them in `jsons_with_embeddings.json`
4. `qury.py` takes a question, finds the most relevant chunks, and answers with the matching video timestamp

## Setup
1. Clone the repo
2. Create a virtual environment and install dependencies: `pip install -r requirements.txt`
3. Place your course videos in `videos/`
4. Run the scripts in the order above
