"""
PDF Processing Service
Handles PDF upload, text extraction, and chunking
"""

import pdfplumber
import io
import re
from typing import Dict, List, Tuple
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


class PDFProcessingService:
    """Service for PDF text extraction and processing"""
    
    @staticmethod
    def extract_text_from_pdf(pdf_content: bytes) -> Dict:
        """
        Extract text from PDF bytes
        
        Args:
            pdf_content: PDF file as bytes
            
        Returns:
            Dict with extracted text, metadata, and page info
        """
        try:
            result = {
                "success": False,
                "text": "",
                "pages": [],
                "total_pages": 0,
                "metadata": {},
                "error": None
            }
            
            with pdfplumber.open(io.BytesIO(pdf_content)) as pdf:
                result["total_pages"] = len(pdf.pages)
                result["metadata"] = pdf.metadata or {}
                
                all_text = []
                pages_data = []
                
                for page_num, page in enumerate(pdf.pages, 1):
                    page_text = page.extract_text()
                    
                    if page_text:
                        all_text.append(page_text)
                        pages_data.append({
                            "page_number": page_num,
                            "text": page_text,
                            "word_count": len(page_text.split())
                        })
                
                result["text"] = "\n\n".join(all_text)
                result["pages"] = pages_data
                result["success"] = True
                
                logger.info(f"Successfully extracted text from PDF: {result['total_pages']} pages")
                
            return result
            
        except Exception as e:
            logger.error(f"PDF extraction failed: {str(e)}")
            return {
                "success": False,
                "text": "",
                "pages": [],
                "total_pages": 0,
                "metadata": {},
                "error": str(e)
            }
    
    @staticmethod
    def clean_text(text: str) -> str:
        """
        Clean and normalize extracted text
        
        Args:
            text: Raw extracted text
            
        Returns:
            Cleaned text
        """
        # Remove excessive whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove page numbers (common patterns)
        text = re.sub(r'\n\s*\d+\s*\n', '\n', text)
        
        # Remove repeated dashes or underscores
        text = re.sub(r'[-_]{4,}', '', text)
        
        # Normalize quotes
        text = text.replace('"', '"').replace('"', '"')
        text = text.replace(''', "'").replace(''', "'")
        
        # Remove excessive newlines
        text = re.sub(r'\n{3,}', '\n\n', text)
        
        # Strip leading/trailing whitespace
        text = text.strip()
        
        return text
    
    @staticmethod
    def detect_chapters(text: str, total_pages: int) -> List[Dict]:
        """
        Attempt to detect chapter boundaries in text
        
        Args:
            text: Full document text
            total_pages: Total number of pages
            
        Returns:
            List of detected chapters with metadata
        """
        chapters = []
        
        # Common chapter heading patterns
        patterns = [
            r'Chapter\s+(\d+)[:\s]*([^\n]+)',
            r'CHAPTER\s+(\d+)[:\s]*([^\n]+)',
            r'Unit\s+(\d+)[:\s]*([^\n]+)',
            r'UNIT\s+(\d+)[:\s]*([^\n]+)',
            r'Section\s+(\d+)[:\s]*([^\n]+)',
            r'(\d+)\.\s+([A-Z][^\n]{10,50})\n',  # Numbered sections
        ]
        
        for pattern in patterns:
            matches = re.finditer(pattern, text, re.MULTILINE)
            for match in matches:
                chapter_num = match.group(1)
                chapter_title = match.group(2).strip()
                position = match.start()
                
                chapters.append({
                    "number": int(chapter_num) if chapter_num.isdigit() else len(chapters) + 1,
                    "title": chapter_title,
                    "position": position
                })
        
        # If no chapters detected, treat entire document as one chapter
        if not chapters:
            chapters = [{
                "number": 1,
                "title": "Complete Document",
                "position": 0
            }]
        
        # Sort by position
        chapters.sort(key=lambda x: x["position"])
        
        # Assign text ranges
        for i, chapter in enumerate(chapters):
            start_pos = chapter["position"]
            end_pos = chapters[i + 1]["position"] if i < len(chapters) - 1 else len(text)
            chapter["text"] = text[start_pos:end_pos]
        
        logger.info(f"Detected {len(chapters)} chapters")
        return chapters
    
    @staticmethod
    def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 200) -> List[str]:
        """
        Split text into overlapping chunks for processing
        
        Args:
            text: Text to chunk
            chunk_size: Target size of each chunk (characters)
            overlap: Number of overlapping characters
            
        Returns:
            List of text chunks
        """
        if len(text) <= chunk_size:
            return [text]
        
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + chunk_size
            
            # Try to break at sentence boundary
            if end < len(text):
                # Look for sentence ending
                sentence_end = text.rfind('.', start, end)
                if sentence_end > start:
                    end = sentence_end + 1
            
            chunk = text[start:end].strip()
            if chunk:
                chunks.append(chunk)
            
            start = end - overlap
        
        logger.info(f"Split text into {len(chunks)} chunks")
        return chunks
    
    @staticmethod
    def extract_metadata(text: str) -> Dict:
        """
        Extract useful metadata from text
        
        Args:
            text: Document text
            
        Returns:
            Dictionary of metadata
        """
        word_count = len(text.split())
        char_count = len(text)
        
        # Count potential formulas (text with mathematical symbols)
        formula_patterns = r'[∫∑∏√≈≠≤≥±∞∂∇α-ωΑ-Ω]|\\[a-zA-Z]+\{|\$.*?\$'
        formula_matches = re.findall(formula_patterns, text)
        
        return {
            "word_count": word_count,
            "character_count": char_count,
            "estimated_read_time_minutes": word_count // 200,  # Average reading speed
            "contains_formulas": len(formula_matches) > 0,
            "formula_count_estimate": len(formula_matches),
            "has_code": bool(re.search(r'```|def\s+\w+\(|class\s+\w+:', text)),
            "language": "english"  # Could add language detection
        }


# Singleton instance
pdf_service = PDFProcessingService()
