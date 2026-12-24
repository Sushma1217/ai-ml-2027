1. What is a retrieval distance score?
   it gives the score that how far is the query from the chunks that we have

2. What is a distance threshold?
   it is the threhold or limit we set for distancce score, if the score is too far from the question we can decide not to send it to llm.

3. Why should we reject irrelevant chunks?
   by setting up the distance threhold so we can filterout the irrelevant chunks using the distance score.

4. Does a good retrieval score guarantee a correct answer?
   no it will give the match score thats it, does not gurantee a correct anser.

5. What should a RAG application do when the answer is missing?
   it should handle the exception and show a msg that no relevant info found and stop further execution

# interview

1. Why do we need a distance threshold?
   Sometimes Chroma returns chunks that are not useful for the question. A threshold helps us reject very poor matches instead of sending them to the LLM.

2. What happens if every retrieved chunk is rejected?
   We stop the process and tell the user that the documents don't contain relevant information. We don't need to call the LLM.

3. Can the LLM still give a wrong answer even when retrieval is good?
   Yes. The retrieved chunk might be relevant but the LLM may misunderstand it. That's why we also need to check whether the generated answer is supported by the document.

4. Should we use the same threshold for every RAG application?
   No. It depends on the embedding model, distance metric, documents and questions. We should test it using real examples.

Interview questions — practical scenarios
These are the kinds of answers I want you to practise saying naturally in an interview.

1. Your RAG application gives an answer even though the PDF doesn't contain that information. What would you do?

   First, I would check what chunks were retrieved. If they are not relevant, I would reject them using a distance threshold. I would also instruct the LLM to say when the answer is missing instead of guessing.

2. Your application rejects a question even though the answer is present in the PDF. What could be wrong?

   The threshold might be too strict. I would check the retrieved distance scores and see whether the correct chunk is being filtered out. I would also check the chunking and embedding model.

3. Is checking the distance score enough to guarantee a correct answer?

   No. It only tells us how close the retrieved content is to the question. We still need to check whether the content actually answers the question.

4. Why not send every retrieved chunk directly to the LLM?

   Because some chunks may not be useful. Sending irrelevant information can confuse the LLM and increase the chance of a wrong answer. I would first check the retrieved content and keep the useful chunks.
