## The retriever sees chunks, not documents

A retrieval system does not reason over an entire document when it searches. It compares the query against smaller text units called chunks. The quality of those units directly affects which evidence reaches the language model.

## Why chunk size matters

- A very small chunk can match a narrow phrase but lose the context needed to answer a question.
- A very large chunk keeps more context but may contain unrelated ideas and consume more of the model's input budget.
- A useful chunk should be focused enough to retrieve and complete enough to understand independently.

## What overlap protects

A fixed boundary can divide one fact across two chunks. Overlap repeats the last words of one chunk at the beginning of the next so that boundary context survives.

Without overlap:

- Refunds are accepted within
- thirty days of delivery.

With overlap:

- Refunds are accepted within thirty
- within thirty days of delivery.

The second version leaves a complete and independently retrievable policy statement near the boundary.

## Window movement

The next chunk begins after:

$$
\text{step} = \text{chunk size} - \text{overlap}
$$

The overlap must be smaller than the chunk size. Otherwise the window cannot move forward.

## Complexity

Let T be the number of words in the document. Splitting and constructing the chunks takes O(T) time, excluding the repeated output introduced by overlap.