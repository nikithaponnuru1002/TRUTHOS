import unittest

from backend import normalize_gemini_evidence


class GeminiEvidenceSchemaTests(unittest.TestCase):
    def test_normalizes_to_required_schema(self):
        raw = {
            "summary": "Evidence extracted from the content.",
            "official_domain": True,
            "trusted_publisher": False,
            "publisher_name": "Example Publisher",
            "organization": "Example Org",
            "https": True,
            "ssl_valid": False,
            "domain_age": "medium",
            "domain_reputation": "good",
            "page_type": "news",
            "writing_quality": "high",
            "grammar_quality": "good",
            "readability": "medium",
            "logical_consistency": "strong",
            "citations": True,
            "citation_quality": "high",
            "source_transparency": True,
            "fact_check_needed": False,
            "fake_claims": False,
            "misinformation_detected": False,
            "bias_level": "low",
            "emotional_manipulation": False,
            "clickbait": False,
            "urgency": False,
            "scam_keywords_detected": False,
            "contains_statistics": False,
            "statistics_supported": True,
            "contains_medical_claims": False,
            "contains_financial_claims": False,
            "contains_political_claims": False,
            "contains_ai_generated_patterns": False,
            "image_manipulation_suspected": False,
            "source_reputation": "good",
            "content_reliability": "high",
            "claim_analysis": [{"claim": "Example claim", "claim_type": "fact", "verifiable": True, "confidence": 0.92}],
            "positive_evidence": ["Official domain detected."],
            "negative_evidence": [],
            "recommendations": ["Verify the claim with an official source."],
            "confidence": 0.91,
        }

        normalized = normalize_gemini_evidence(raw)

        self.assertEqual(normalized["summary"], "Evidence extracted from the content.")
        self.assertTrue(normalized["official_domain"])
        self.assertFalse(normalized["trusted_publisher"])
        self.assertEqual(normalized["claim_analysis"][0]["claim_type"], "fact")
        self.assertEqual(normalized["positive_evidence"][0], "Official domain detected.")
        self.assertIsInstance(normalized["confidence"], float)

    def test_defaults_are_applied_for_missing_values(self):
        normalized = normalize_gemini_evidence({})

        self.assertIsInstance(normalized["official_domain"], bool)
        self.assertIsInstance(normalized["trusted_publisher"], bool)
        self.assertEqual(normalized["domain_age"], "unknown")
        self.assertEqual(normalized["claim_analysis"], [])
        self.assertEqual(normalized["positive_evidence"], [])
        self.assertEqual(normalized["negative_evidence"], [])
        self.assertEqual(normalized["recommendations"], [])
        self.assertEqual(normalized["confidence"], 0.0)


if __name__ == "__main__":
    unittest.main()
