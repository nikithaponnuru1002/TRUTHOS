from typing import Optional


def normalize_gemini_evidence(raw_evidence: Optional[dict]) -> dict:
    if not isinstance(raw_evidence, dict):
        raw_evidence = {}

    def bool_value(key: str, default: bool = False) -> bool:
        value = raw_evidence.get(key, default)
        if isinstance(value, bool):
            return value
        if isinstance(value, (int, float)):
            return bool(value)
        if isinstance(value, str):
            return value.strip().lower() in {"true", "yes", "1", "y"}
        return default

    def str_value(key: str, default: str = "") -> str:
        value = raw_evidence.get(key, default)
        if isinstance(value, str):
            return value.strip()
        return str(value) if value is not None else default

    def float_value(key: str, default: float = 0.0) -> float:
        value = raw_evidence.get(key, default)
        try:
            return float(value)
        except (TypeError, ValueError):
            return default

    def list_value(key: str) -> list:
        value = raw_evidence.get(key, [])
        return value if isinstance(value, list) else []

    claim_analysis = []
    for item in list_value("claim_analysis"):
        if not isinstance(item, dict):
            continue
        claim_type = str(item.get("claim_type", "fact")).lower()
        if claim_type not in {"fact", "opinion", "statistic", "prediction"}:
            claim_type = "fact"
        
        item_verifiable = item.get("verifiable", False)
        if isinstance(item_verifiable, str):
            item_verifiable = item_verifiable.strip().lower() in {"true", "yes", "1", "y"}
        
        item_confidence = item.get("confidence", 0.0)
        try:
            item_confidence = float(item_confidence)
        except (TypeError, ValueError):
            item_confidence = 0.0
        
        claim_analysis.append({
            "claim": str(item.get("claim", "")),
            "claim_type": claim_type,
            "verifiable": bool(item_verifiable),
            "confidence": round(item_confidence, 2),
        })

    citations = bool_value("citations")
    if not raw_evidence.get("citations") and raw_evidence.get("source_citations_found") is not None:
        citations = bool_value("source_citations_found")

    misinformation_detected = bool_value("misinformation_detected")
    if raw_evidence.get("misinformation_detected") is None and raw_evidence.get("misinformation_risk") is not None:
        misinformation_detected = bool_value("misinformation_risk")

    content_reliability = str_value("content_reliability", "medium")
    if not content_reliability and raw_evidence.get("overall_quality") is not None:
        content_reliability = str_value("overall_quality", "medium")

    domain_reputation = str_value("domain_reputation", "unknown")
    source_reputation = str_value("source_reputation", domain_reputation or "unknown")

    return {
        "summary": str_value("summary", ""),
        "official_domain": bool_value("official_domain"),
        "trusted_publisher": bool_value("trusted_publisher"),
        "publisher_name": str_value("publisher_name", ""),
        "organization": str_value("organization", ""),
        "https": bool_value("https"),
        "ssl_valid": bool_value("ssl_valid"),
        "domain_age": str_value("domain_age", "unknown"),
        "domain_reputation": domain_reputation or "unknown",
        "page_type": str_value("page_type", "other"),
        "writing_quality": str_value("writing_quality", "medium"),
        "grammar_quality": str_value("grammar_quality", "average"),
        "readability": str_value("readability", "medium"),
        "logical_consistency": str_value("logical_consistency", "moderate"),
        "citations": citations,
        "citation_quality": str_value("citation_quality", "none"),
        "source_transparency": bool_value("source_transparency"),
        "fact_check_needed": bool_value("fact_check_needed"),
        "fake_claims": bool_value("fake_claims"),
        "misinformation_detected": misinformation_detected,
        "bias_level": str_value("bias_level", "medium"),
        "emotional_manipulation": bool_value("emotional_manipulation"),
        "clickbait": bool_value("clickbait"),
        "urgency": bool_value("urgency"),
        "scam_keywords_detected": bool_value("scam_keywords_detected"),
        "contains_statistics": bool_value("contains_statistics"),
        "statistics_supported": bool_value("statistics_supported"),
        "contains_medical_claims": bool_value("contains_medical_claims"),
        "contains_financial_claims": bool_value("contains_financial_claims"),
        "contains_political_claims": bool_value("contains_political_claims"),
        "contains_ai_generated_patterns": bool_value("contains_ai_generated_patterns"),
        "image_manipulation_suspected": bool_value("image_manipulation_suspected"),
        "source_reputation": source_reputation or "unknown",
        "content_reliability": content_reliability or "medium",
        "claim_analysis": claim_analysis,
        "positive_evidence": list_value("positive_evidence"),
        "negative_evidence": list_value("negative_evidence"),
        "recommendations": list_value("recommendations"),
        "confidence": round(float_value("confidence", 0.0), 2),
    }
