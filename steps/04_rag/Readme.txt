STEP 04 - RETRIEVAL AND RAG
Course link: Chunking, embeddings, vector search, hybrid retrieval and permissions.

WHAT ARE WE DOING?
Split company policy files by paragraph, attach source IDs and roles, retrieve relevant chunks, and send candidates to the model in Ollama mode.

WHY?
Company policy changes over time. Providing evidence at answer time is more appropriate than retraining the model every time a policy changes.

HOW?
Read retailops/retrieval.py and ollama_client.py. In demo mode, a synonym-aware keyword scorer returns matching paragraphs. In Ollama mode, nomic-embed-text converts the query and allowed chunks to vectors. NumPy calculates cosine similarity and combines it with keyword scores. Document embeddings are cached in memory. Staff-only policies are filtered out before scoring.

CHECKPOINT
  python -c "from retailops.retrieval import search; from retailops.security import authenticate; print(search('Can I return a damaged product?',authenticate('demo-alex')))"
Expected: a damaged-item policy with source ID returns:2.

For semantic retrieval, first verify Ollama is running and nomic-embed-text is installed, then use:
  python -c "from retailops.retrieval import search; from retailops.security import authenticate; print(search('Can I return a damaged product?',authenticate('demo-alex'),'ollama'))"

WHAT WE ACCOMPLISH
We have a small permission-aware retrieval pipeline with source citations and explicit keyword fallback. This is not a scalable vector database or a full production RAG system.
Next: let the model choose permitted operations and evidence.
