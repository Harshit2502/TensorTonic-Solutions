import math

def create_chunk_embeddings(chunks, token_embeddings, attention_masks):
    records = []
    for chunk,vectors,mask in zip(chunks,token_embeddings,attention_masks):
        real_vectors=[vector for vector,keep in zip(vectors,mask) if keep==1]
        dimension = len(vectors[0])
        pooled = [
            sum(vector[index] for vector in real_vectors)/len(real_vectors)
            for index in range(dimension)
        ]
        norm = math.sqrt(sum(value*value for value in pooled))
        embedding = [value/norm for value in pooled] if norm else[0.0]*dimension

        record = dict(chunk)
        record["embedding"] = embedding
        records.append(record)

    return records