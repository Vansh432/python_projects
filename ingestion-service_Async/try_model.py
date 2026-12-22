from app.model import Document

a= Document(id=1,title="First",description="It is first description")
b= Document(id=2,title="second",description="It is First description")
c= Document(id=3,title="third",description="It is first description")

print(a.content_hash==b.content_hash)
print(a.content_hash==c.content_hash)


def unique_document(documents:list[Document])->list[Document]:
    seen: set[str]=set()
    unique: list[Document]=[]
    
    for doc in documents:
        if doc.content_hash not in seen:
            unique.append(doc)
            seen.add(doc.content_hash)
        
    return unique        


print([doc.id for doc in unique_document([a, b, c])])