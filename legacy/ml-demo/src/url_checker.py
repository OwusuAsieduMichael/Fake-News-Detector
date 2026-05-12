"""
URL Credibility Checker
Analyzes URLs for credibility indicators
"""

import re
from urllib.parse import urlparse


class URLCredibilityChecker:
    """Checks URL credibility for news sources"""
    
    def __init__(self):
        # Trusted news domains
        self.trusted_domains = {
            'bbc.com', 'bbc.co.uk', 'reuters.com', 'apnews.com',
            'nytimes.com', 'washingtonpost.com', 'theguardian.com',
            'cnn.com', 'npr.org', 'pbs.org', 'bloomberg.com',
            'wsj.com', 'ft.com', 'economist.com', 'nature.com',
            'science.org', 'scientificamerican.com'
        }
        
        # Suspicious patterns
        self.suspicious_patterns = [
            r'\d{4,}',  # Many numbers in domain
            r'(free|click|win|prize|urgent)',  # Suspicious words
            r'\.xyz$|\.top$|\.club$',  # Suspicious TLDs
        ]
    
    def extract_urls(self, text):
        """
        Extract URLs from text
        
        Args:
            text (str): Text containing URLs
            
        Returns:
            list: List of URLs found
        """
        url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
        return re.findall(url_pattern, text)
    
    def check_url(self, url):
        """
        Check URL credibility
        
        Args:
            url (str): URL to check
            
        Returns:
            dict: Credibility analysis
        """
        try:
            parsed = urlparse(url)
            domain = parsed.netloc.lower()
            
            # Remove www.
            domain = domain.replace('www.', '')
            
            result = {
                'url': url,
                'domain': domain,
                'is_trusted': False,
                'credibility_score': 50,
                'warnings': []
            }
            
            # Check if trusted domain
            if any(trusted in domain for trusted in self.trusted_domains):
                result['is_trusted'] = True
                result['credibility_score'] = 90
                return result
            
            # Check for suspicious patterns
            for pattern in self.suspicious_patterns:
                if re.search(pattern, domain):
                    result['credibility_score'] -= 15
                    result['warnings'].append(f"Suspicious pattern in domain")
            
            # Check HTTPS
            if parsed.scheme != 'https':
                result['credibility_score'] -= 10
                result['warnings'].append("Not using HTTPS")
            
            # Check domain length
            if len(domain) > 30:
                result['credibility_score'] -= 10
                result['warnings'].append("Unusually long domain name")
            
            # Check for IP address
            if re.match(r'\d+\.\d+\.\d+\.\d+', domain):
                result['credibility_score'] -= 30
                result['warnings'].append("Using IP address instead of domain")
            
            result['credibility_score'] = max(0, min(100, result['credibility_score']))
            
            return result
            
        except Exception as e:
            return {
                'url': url,
                'error': str(e),
                'credibility_score': 0
            }
    
    def analyze_text_urls(self, text):
        """
        Analyze all URLs in text
        
        Args:
            text (str): Text to analyze
            
        Returns:
            dict: URL analysis results
        """
        urls = self.extract_urls(text)
        
        if not urls:
            return {
                'url_count': 0,
                'urls': [],
                'average_credibility': None
            }
        
        results = [self.check_url(url) for url in urls]
        
        avg_credibility = sum(r['credibility_score'] for r in results) / len(results)
        
        return {
            'url_count': len(urls),
            'urls': results,
            'average_credibility': round(avg_credibility, 2),
            'has_trusted_sources': any(r.get('is_trusted', False) for r in results)
        }


def check_domain_age(domain):
    """
    Check domain age (placeholder - requires WHOIS API)
    
    Args:
        domain (str): Domain name
        
    Returns:
        dict: Domain age info
    """
    # This is a placeholder. In production, use WHOIS API
    return {
        'domain': domain,
        'note': 'Domain age checking requires WHOIS API integration'
    }


if __name__ == "__main__":
    # Test URL checker
    checker = URLCredibilityChecker()
    
    test_urls = [
        "https://www.bbc.com/news/article",
        "http://suspicious-news-site123.xyz/breaking",
        "https://192.168.1.1/news"
    ]
    
    for url in test_urls:
        result = checker.check_url(url)
        print(f"\nURL: {url}")
        print(f"Domain: {result['domain']}")
        print(f"Credibility Score: {result['credibility_score']}/100")
        print(f"Trusted: {result.get('is_trusted', False)}")
        if result.get('warnings'):
            print(f"Warnings: {', '.join(result['warnings'])}")
