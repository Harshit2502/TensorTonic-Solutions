## From token vectors to one chunk embedding

An embedding is a list of numbers that represents meaning. An embedding model commonly produces one vector for every token, where a token is a word or part of a word. Retrieval needs one vector for the complete chunk.

Masked mean pooling solves this by ignoring padding vectors and averaging only the real token vectors. L2 normalization then scales the result to a standard length, allowing cosine similarity to compare vector directions consistently.

## Why the embedding stays on the chunk

The vector makes semantic search possible, but the original text and source are the evidence a person can read and cite. Store the final vector under the embedding key on a copy of the same chunk dictionary. The next retrieval step can then compare the vector while still returning the chunk id, text, source, and any additional metadata.