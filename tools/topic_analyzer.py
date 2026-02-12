import re
from collections import Counter
from langchain.tools import tool


@tool
def analyze_content_topics(content: str) -> str:
    """Analyze website content to identify main topics and themes.
    
    Args:
        content: The website content to analyze
    
    Returns:
        Identified topics and key phrases
    """
    try:
        # Extract words and find frequently occurring ones
        words = re.findall(r'\b[a-z]{4,}\b', content.lower())
        
        # Remove common stopwords
        stopwords = {
            'the', 'and', 'that', 'this', 'with', 'from', 'have', 'been', 
            'will', 'your', 'their', 'what', 'which', 'when', 'where'
        }
        
        filtered_words = [w for w in words if w not in stopwords and len(w) > 3]
        
        # Count word frequency
        word_freq = Counter(filtered_words)
        top_words = word_freq.most_common(15)
        
        # Extract 2-word phrases
        phrases = re.findall(r'\b([a-z]{4,}\s[a-z]{4,})\b', content.lower())
        phrase_freq = Counter(phrases)
        top_phrases = phrase_freq.most_common(10)
        
        analysis = f"""
Top Keywords Found: {[word for word, count in top_words]}
Top Phrases Found: {[phrase for phrase, count in top_phrases]}

Keyword Frequency:
{', '.join([f'{word}({count})' for word, count in top_words[:10]])}

Phrase Frequency:
{', '.join([f'{phrase}({count})' for phrase, count in top_phrases[:5]])}
"""
        return analysis
        
    except Exception as e:
        return f"Error analyzing content: {str(e)}"
