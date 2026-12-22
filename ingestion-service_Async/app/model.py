import hashlib
from dataclasses import dataclass

@dataclass(frozen=True)
class Document:
    id: int
    title: str
    description: str    
    
    @property
    def content_hash(self)->str:
        normalized=" ".join(self.description.split()).lower()
        return hashlib.sha256(normalized.encode()).hexdigest()
    
    
     