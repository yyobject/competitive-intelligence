#!/usr/bin/env python3
"""
Competitive Intelligence Data Organizer

Helper script to structure and organize competitive intelligence research data.
"""

import json
from datetime import datetime
from typing import Dict, List, Any


class CompetitorProfile:
    """Data structure for organizing competitor information."""
    
    def __init__(self, name: str):
        self.name = name
        self.data = {
            "name": name,
            "last_updated": datetime.now().isoformat(),
            "company_overview": {
                "founded": "",
                "headquarters": "",
                "team_size": "",
                "funding": "",
                "key_investors": [],
                "leadership": []
            },
            "product": {
                "core_capabilities": [],
                "unique_differentiation": [],
                "technology_stack": {},
                "pricing": {
                    "model": "",
                    "tiers": []
                }
            },
            "market_position": {
                "target_segments": [],
                "geographic_focus": [],
                "market_share_indicators": {}
            },
            "go_to_market": {
                "sales_motion": "",
                "marketing_channels": [],
                "partnerships": []
            },
            "competitive_assessment": {
                "strengths": [],
                "weaknesses": [],
                "threat_level": "",
                "customer_sentiment": {
                    "positive_themes": [],
                    "negative_themes": [],
                    "ratings": {}
                }
            },
            "recent_developments": [],
            "sources": []
        }
    
    def add_strength(self, strength: str, evidence: str):
        """Add a competitive strength with supporting evidence."""
        self.data["competitive_assessment"]["strengths"].append({
            "strength": strength,
            "evidence": evidence
        })
    
    def add_weakness(self, weakness: str, evidence: str):
        """Add a competitive weakness with supporting evidence."""
        self.data["competitive_assessment"]["weaknesses"].append({
            "weakness": weakness,
            "evidence": evidence
        })
    
    def add_development(self, date: str, description: str):
        """Add a recent development or news item."""
        self.data["recent_developments"].append({
            "date": date,
            "description": description
        })
    
    def add_source(self, url: str, source_type: str, accessed_date: str = None):
        """Add a research source."""
        if not accessed_date:
            accessed_date = datetime.now().strftime("%Y-%m-%d")
        self.data["sources"].append({
            "url": url,
            "type": source_type,
            "accessed": accessed_date
        })
    
    def to_json(self, filepath: str = None) -> str:
        """Export profile to JSON."""
        json_str = json.dumps(self.data, indent=2)
        if filepath:
            with open(filepath, 'w') as f:
                f.write(json_str)
        return json_str
    
    def from_json(self, json_str: str):
        """Import profile from JSON."""
        self.data = json.loads(json_str)
        self.name = self.data["name"]


class CompetitiveMatrix:
    """Create and manage feature comparison matrices."""
    
    def __init__(self):
        self.categories = []
        self.competitors = []
        self.matrix = {}
    
    def add_competitor(self, name: str):
        """Add a competitor to the matrix."""
        if name not in self.competitors:
            self.competitors.append(name)
    
    def add_category(self, category: str):
        """Add a feature category."""
        if category not in self.categories:
            self.categories.append(category)
            self.matrix[category] = {}
    
    def set_capability(self, category: str, competitor: str, status: str, notes: str = ""):
        """
        Set competitor capability for a feature category.
        
        Args:
            category: Feature category
            competitor: Competitor name
            status: One of "yes", "no", "limited", "beta", "roadmap"
            notes: Additional context
        """
        if category not in self.categories:
            self.add_category(category)
        if competitor not in self.competitors:
            self.add_competitor(competitor)
        
        self.matrix[category][competitor] = {
            "status": status,
            "notes": notes
        }
    
    def to_markdown_table(self) -> str:
        """Export matrix as markdown table."""
        # Create header
        header = "| Feature Category |"
        for comp in self.competitors:
            header += f" {comp} |"
        
        separator = "|" + "---|" * (len(self.competitors) + 1)
        
        # Create rows
        rows = [header, separator]
        
        status_symbols = {
            "yes": "✅",
            "no": "❌",
            "limited": "⚠️",
            "beta": "⚠️ Beta",
            "roadmap": "🚀"
        }
        
        for category in self.categories:
            row = f"| **{category}** |"
            for comp in self.competitors:
                if comp in self.matrix.get(category, {}):
                    status = self.matrix[category][comp]["status"]
                    symbol = status_symbols.get(status.lower(), status)
                    row += f" {symbol} |"
                else:
                    row += " - |"
            rows.append(row)
        
        return "\n".join(rows)


def calculate_threat_level(
    product_rating: int,
    market_position: int,
    momentum: int,
    funding_level: int
) -> str:
    """
    Calculate competitive threat level based on multiple factors.
    
    Args:
        product_rating: 1-5 rating of product capabilities
        market_position: 1-5 rating of market position
        momentum: 1-5 rating of growth momentum
        funding_level: 1-5 rating of funding/resources
    
    Returns:
        Threat level: "critical", "high", "moderate", "low", "minimal"
    """
    avg_score = (product_rating + market_position + momentum + funding_level) / 4
    
    if avg_score >= 4.5:
        return "critical"
    elif avg_score >= 3.5:
        return "high"
    elif avg_score >= 2.5:
        return "moderate"
    elif avg_score >= 1.5:
        return "low"
    else:
        return "minimal"


if __name__ == "__main__":
    # Example usage
    
    # Create a competitor profile
    competitor = CompetitorProfile("Example Competitor")
    
    # Add information
    competitor.data["company_overview"]["founded"] = "2020"
    competitor.data["company_overview"]["headquarters"] = "San Francisco, CA"
    
    competitor.add_strength(
        "Strong AI capabilities",
        "Rated 4.8/5 on G2 for AI features"
    )
    
    competitor.add_weakness(
        "Limited enterprise features",
        "Customer reviews mention lack of SSO and advanced security"
    )
    
    competitor.add_development(
        "2024-01-15",
        "Raised $50M Series B led by Sequoia"
    )
    
    competitor.add_source(
        "https://example.com",
        "company_website",
        "2024-02-01"
    )
    
    # Export to JSON
    print("Competitor Profile JSON:")
    print(competitor.to_json())
    
    print("\n" + "="*80 + "\n")
    
    # Create a feature comparison matrix
    matrix = CompetitiveMatrix()
    
    matrix.add_competitor("Your Product")
    matrix.add_competitor("Competitor A")
    matrix.add_competitor("Competitor B")
    
    matrix.set_capability("AI Writing", "Your Product", "yes", "Best in class")
    matrix.set_capability("AI Writing", "Competitor A", "yes", "Good quality")
    matrix.set_capability("AI Writing", "Competitor B", "limited", "Basic features")
    
    matrix.set_capability("Templates", "Your Product", "yes")
    matrix.set_capability("Templates", "Competitor A", "no")
    matrix.set_capability("Templates", "Competitor B", "yes")
    
    matrix.set_capability("API Access", "Your Product", "roadmap")
    matrix.set_capability("API Access", "Competitor A", "yes")
    matrix.set_capability("API Access", "Competitor B", "yes")
    
    print("Feature Comparison Matrix:")
    print(matrix.to_markdown_table())
    
    print("\n" + "="*80 + "\n")
    
    # Calculate threat level
    threat = calculate_threat_level(
        product_rating=4,
        market_position=3,
        momentum=5,
        funding_level=4
    )
    print(f"Calculated Threat Level: {threat}")
