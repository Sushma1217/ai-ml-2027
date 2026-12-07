What is recursive text splitting?
recursive text splitting is chunking larger structural boundaries like paragraphs then sentences and then words etc

Why does it try paragraph boundaries before word boundaries?
because to preserve semantic context and keep related ideas together.

Difference between word-based and character-based chunking.
word-based - chunking of words, whitespace
character-based - chunking each characters

What is a LangChain Document?
its object that stores two things like page content and metadata

Difference between page_content and metadata.
page_content = the actual text or information
metadata - a supporting information which contains the source, provide useful context

Why do we preserve source and page information?
because it helps to know where the information or text come from, understand the context which makes to idetify the source of the information easily.

What does add_start_index=True do?
adds the character position in original document where each chunk begins

Why should metadata be stored alongside embeddings?
Metadata should be stored alongside embeddings to enable pre-filtering during search, provide source citations for generated answers

How does metadata help provide citations in RAG?
metadata used to provide source references alongside LLM_generated answers.

# interview

1. What is RecursiveCharacterTextSplitter?
   MODEL ANSWER
   It is a text splitter that tries a sequence of separators, starting with larger structural boundaries such as paragraphs and moving to smaller boundaries such as lines, spaces and individual characters when necessary.

2. What is the default unit of chunk_size in RecursiveCharacterTextSplitter?
   MODEL ANSWER
   It is characters by default, because the default length function is len. It can be configured to measure using another length function.

3. What is a LangChain Document object?
   MODEL ANSWER
   It is a data structure that holds page_content, which contains the actual text, and metadata, which stores additional information about the source or document.

4. Why is metadata important in RAG?
   MODEL ANSWER
   It helps identify where retrieved content originated, supports filtering and allows applications to provide source references such as filenames and page numbers.

5. What does add_start_index do?
   MODEL ANSWER
   It adds the starting character offset of each chunk in its original source text to the chunk metadata.

6. Does the text splitter automatically identify the PDF filename and page number?
   MODEL ANSWER
   No. A document loader or application needs to supply that metadata. The splitter carries existing metadata to the resulting chunks.
