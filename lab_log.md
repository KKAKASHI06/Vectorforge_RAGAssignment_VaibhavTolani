# VectorForge – Stage 4 Lab Log

## 1. No RAG vs RAG: Hallucination Example

We tested the question:

**"What is the maximum number of credits a full-time B.Tech student can register for in one semester?"**

The Vanilla LLM (No RAG) incorrectly answered **26 credits**, whereas the actual maximum specified in the campus handbook is **30 credits**.

When we tested the same question using Hybrid RAG, the system retrieved relevant information from the handbook and correctly answered **30 credits**.

This demonstrates how RAG can reduce hallucinations by grounding responses in retrieved documents rather than relying entirely on the LLM's pre-trained knowledge.

## 2. Keyword, Semantic and Hybrid Retrieval Comparison

We evaluated all three retrieval methods using four different types of questions.

- **Keyword Search** performed best for exact-match queries. For example, it successfully matched the exact course code CV110.
- **Semantic Search** performed best for conceptual and paraphrased queries. It understood the question about changing branches after joining the institute.
- **Hybrid Search** performed best for mixed and standard factual queries. It retrieved the relevant information for questions about grade appeals and the maximum credit limit.

Overall, Hybrid Search provided the most consistent results by combining keyword-based and semantic retrieval.

## 3. Handling Unanswerable Questions

We tested the question:

**"Who is the current Prime Minister of India?"**

The Vanilla LLM correctly answered using its general knowledge. However, Hybrid RAG responded:

*"I could not find this information in the campus handbook."*

This was the expected behaviour because the question was unrelated to the provided handbook. The application safely refused to generate an answer without supporting context and displayed no irrelevant source chunks.

## 4. Reading Takeaways – Gao et al. (2024), Section II

- **Indexing:** The paper explains how documents are divided into smaller chunks, converted into vector embeddings and stored for efficient retrieval. We followed this approach by splitting the campus handbook into 500-character chunks with 50-character overlap, embedding them using MiniLM and storing them in ChromaDB.

- **Retrieval:** The paper describes retrieving the most relevant chunks for a user's query. We implemented keyword and semantic retrieval and compared their performance. We also implemented Hybrid Search using Reciprocal Rank Fusion (RRF), combining the strengths of both methods.

- **Generation:** The paper explains how the original query and retrieved documents are provided to the LLM to generate an answer. In CampusHelp AI, we used a context-based prompt that instructs the LLM to answer using only the handbook, cite chunk IDs and refuse questions when the required information is unavailable.

## Conclusion

The experiments demonstrated that RAG improves factual reliability by grounding answers in provided documents. Keyword and Semantic retrieval performed well for different query types, while Hybrid retrieval delivered the most consistent overall performance. The application also successfully handled questions outside the handbook's scope without generating unsupported answers.