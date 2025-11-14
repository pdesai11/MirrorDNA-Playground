"""
Obsidian Vault RAG System
Paul-Desai approach: semantic search via FAISS + sentence-transformers
Persistent memory with source citations
"""

import os
import re
import hashlib
from pathlib import Path
from typing import List, Dict, Tuple, Optional
import frontmatter
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
import pickle


class ObsidianVaultRAG:
    """
    RAG system for Obsidian markdown vaults.
    Implements semantic search with FAISS for persistent memory.
    """

    def __init__(
        self,
        vault_path: str,
        embedding_model: str = "all-MiniLM-L6-v2",
        index_path: Optional[str] = None,
        chunk_size: int = 500,
        chunk_overlap: int = 50
    ):
        """
        Initialize Obsidian RAG system.

        Args:
            vault_path: Path to Obsidian vault directory
            embedding_model: Sentence-transformer model name
            index_path: Path to save/load FAISS index
            chunk_size: Size of text chunks for embedding
            chunk_overlap: Overlap between chunks
        """
        self.vault_path = Path(vault_path)
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

        # Initialize embedding model
        print(f"Loading embedding model: {embedding_model}")
        self.encoder = SentenceTransformer(embedding_model)
        self.embedding_dim = self.encoder.get_sentence_embedding_dimension()

        # Storage for document chunks and metadata
        self.chunks: List[str] = []
        self.metadata: List[Dict] = []

        # FAISS index
        self.index: Optional[faiss.IndexFlatL2] = None
        self.index_path = index_path or str(self.vault_path / ".faiss_index")

        # Load or build index
        if self._index_exists():
            self.load_index()
        else:
            self.build_index()

    def _index_exists(self) -> bool:
        """Check if saved index exists."""
        return (
            os.path.exists(f"{self.index_path}.faiss") and
            os.path.exists(f"{self.index_path}.pkl")
        )

    def _get_vault_files(self) -> List[Path]:
        """Get all markdown files from vault."""
        markdown_files = []
        for file_path in self.vault_path.rglob("*.md"):
            # Skip hidden files and templates
            if not any(part.startswith('.') for part in file_path.parts):
                markdown_files.append(file_path)
        return markdown_files

    def _parse_markdown(self, file_path: Path) -> Dict:
        """Parse markdown file with frontmatter."""
        with open(file_path, 'r', encoding='utf-8') as f:
            post = frontmatter.load(f)

        return {
            "path": str(file_path),
            "filename": file_path.name,
            "frontmatter": post.metadata,
            "content": post.content,
            "title": post.metadata.get('title', file_path.stem)
        }

    def _chunk_text(self, text: str) -> List[str]:
        """Split text into overlapping chunks."""
        # Remove excessive whitespace
        text = re.sub(r'\n\s*\n', '\n\n', text)

        words = text.split()
        chunks = []

        for i in range(0, len(words), self.chunk_size - self.chunk_overlap):
            chunk = ' '.join(words[i:i + self.chunk_size])
            if chunk.strip():
                chunks.append(chunk)

        return chunks

    def build_index(self):
        """Build FAISS index from vault documents."""
        print(f"Building index from vault: {self.vault_path}")

        # Clear existing data
        self.chunks = []
        self.metadata = []

        # Process all markdown files
        files = self._get_vault_files()
        print(f"Found {len(files)} markdown files")

        for file_path in files:
            doc = self._parse_markdown(file_path)
            chunks = self._chunk_text(doc["content"])

            for chunk_idx, chunk in enumerate(chunks):
                self.chunks.append(chunk)
                self.metadata.append({
                    "source_file": doc["filename"],
                    "source_path": doc["path"],
                    "title": doc["title"],
                    "chunk_index": chunk_idx,
                    "total_chunks": len(chunks),
                    "frontmatter": doc["frontmatter"]
                })

        print(f"Created {len(self.chunks)} chunks from {len(files)} documents")

        # Generate embeddings
        if len(self.chunks) > 0:
            print("Generating embeddings...")
            embeddings = self.encoder.encode(
                self.chunks,
                show_progress_bar=True,
                convert_to_numpy=True
            )

            # Create FAISS index
            self.index = faiss.IndexFlatL2(self.embedding_dim)
            self.index.add(embeddings.astype('float32'))

            print(f"FAISS index built with {self.index.ntotal} vectors")

            # Save index
            self.save_index()
        else:
            print("Warning: No chunks to index!")

    def save_index(self):
        """Save FAISS index and metadata to disk."""
        if self.index is not None:
            # Save FAISS index
            faiss.write_index(self.index, f"{self.index_path}.faiss")

            # Save metadata
            with open(f"{self.index_path}.pkl", 'wb') as f:
                pickle.dump({
                    "chunks": self.chunks,
                    "metadata": self.metadata
                }, f)

            print(f"Index saved to {self.index_path}")

    def load_index(self):
        """Load FAISS index and metadata from disk."""
        try:
            # Load FAISS index
            self.index = faiss.read_index(f"{self.index_path}.faiss")

            # Load metadata
            with open(f"{self.index_path}.pkl", 'rb') as f:
                data = pickle.load(f)
                self.chunks = data["chunks"]
                self.metadata = data["metadata"]

            print(f"Index loaded: {self.index.ntotal} vectors")

        except Exception as e:
            print(f"Error loading index: {e}")
            print("Rebuilding index...")
            self.build_index()

    def search(
        self,
        query: str,
        top_k: int = 5,
        return_scores: bool = True
    ) -> List[Dict]:
        """
        Semantic search in vault.

        Args:
            query: Search query
            top_k: Number of results to return
            return_scores: Include similarity scores

        Returns:
            List of search results with metadata and sources
        """
        if self.index is None or self.index.ntotal == 0:
            return []

        # Generate query embedding
        query_embedding = self.encoder.encode(
            [query],
            convert_to_numpy=True
        ).astype('float32')

        # Search FAISS index
        distances, indices = self.index.search(query_embedding, top_k)

        # Compile results
        results = []
        for idx, (distance, index) in enumerate(zip(distances[0], indices[0])):
            if index < len(self.chunks):
                result = {
                    "rank": idx + 1,
                    "chunk": self.chunks[index],
                    "metadata": self.metadata[index],
                    "source": self.metadata[index]["source_file"],
                    "title": self.metadata[index]["title"],
                }

                if return_scores:
                    # Convert L2 distance to similarity score (0-1)
                    similarity = 1 / (1 + distance)
                    result["similarity"] = float(similarity)
                    result["distance"] = float(distance)

                results.append(result)

        return results

    def get_context_for_query(
        self,
        query: str,
        top_k: int = 3,
        include_metadata: bool = True
    ) -> Tuple[str, List[Dict]]:
        """
        Get formatted context string for LLM with source citations.

        Args:
            query: User query
            top_k: Number of chunks to retrieve
            include_metadata: Include source metadata

        Returns:
            Tuple of (context_string, sources)
        """
        results = self.search(query, top_k=top_k)

        if not results:
            return "No relevant context found in vault.", []

        context_parts = []
        sources = []

        for result in results:
            chunk = result["chunk"]
            source = result["source"]
            title = result["title"]

            # Format context with citation
            context_parts.append(f"[Source: {title}]\n{chunk}")

            # Track sources for anti-hallucination
            sources.append({
                "file": source,
                "title": title,
                "chunk": chunk,
                "similarity": result.get("similarity", 0.0)
            })

        context_string = "\n\n---\n\n".join(context_parts)

        return context_string, sources

    def rebuild_index(self):
        """Force rebuild of the index."""
        self.build_index()


# Singleton instance
_rag_instance = None

def get_rag_system(vault_path: Optional[str] = None) -> ObsidianVaultRAG:
    """Get or create singleton RAG system."""
    global _rag_instance
    if _rag_instance is None:
        if vault_path is None:
            # Default vault path
            vault_path = os.getenv("OBSIDIAN_VAULT_PATH", "./obsidian_vault")
        _rag_instance = ObsidianVaultRAG(vault_path)
    return _rag_instance
