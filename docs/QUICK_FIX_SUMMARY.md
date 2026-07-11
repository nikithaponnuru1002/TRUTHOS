# TruthOS - Quick Fix Summary

> **For immediate reference - See ERROR_REPORT.md for full details**

---

## What's Broken Right Now

### 1. Trust Scores Are Wrong (CRITICAL)
**File:** `gemini_evidence.py:15`

The `bool_value()` function treats "low", "medium", "high" as `True`. This means:
- When AI says urgency is "low" (good), system marks it as True (bad)
- Every boolean evidence field is corrupted
- Trust scores are 50-100 points lower than they should be

**Quick Fix:**
```python
# In gemini_evidence.py, line 15, change:
return value.strip().lower() in {"true", "yes", "1", "y", "high", "medium", "low"}
# To:
return value.strip().lower() in {"true", "yes", "1", "y"}
```

---

### 2. All Claims Show Same Confidence (CRITICAL)
**File:** `gemini_evidence.py:45-46`

The claim loop reads from the wrong dictionary. Every claim gets the same values.

**Quick Fix:**
```python
# In the for loop, change:
"verifiable": bool_value("verifiable", False),
"confidence": round(float_value("confidence", 0.0), 2),
# To:
"verifiable": bool(item.get("verifiable", False)),
"confidence": round(float(item.get("confidence", 0.0)), 2),
```

---

### 3. Three Different Verdicts for Same Score (CRITICAL)
**Files:** `backend.py` and `app.py`

Three different classification systems show different labels:
- Score 75: "Use With Caution" vs "Moderate Trust" vs "Likely Genuine"

**Quick Fix:**
In `app.py`, change `generate_text_report()` (line 23-32) to use:
```python
verdict_label = report.get("verdict", "Needs Manual Verification")
```

---

### 4. Six Scoring Features Never Run (CRITICAL)
**File:** `backend.py:970-1065`

These checks never trigger because the data is never computed:
- Excessive caps lock
- Excessive exclamation marks
- Repetitive wording
- Suspicious numbers
- Poor grammar
- Poor readability

**Quick Fix:**
Add to `analyze_content_patterns()` in `backend.py`:
```python
total_chars = len(content)
uppercase_chars = sum(1 for c in content if c.isupper())
uppercase_ratio = uppercase_chars / max(total_chars, 1)

exclamation_count = content.count('!')

words = content.lower().split()
word_freq = {}
for word in words:
    word_freq[word] = word_freq.get(word, 0) + 1
repeated_words = sum(1 for count in word_freq.values() if count >= 3)

suspicious_numbers = bool(re.search(r'\$\d{1,3}(,\d{3})+|\d{1,3}%', content))

sentences = re.split(r'[.!?]+', content)
avg_sentence_length = len(words) / max(len(sentences), 1)
grammar_quality = "good" if avg_sentence_length < 30 else "poor"
readability = "good" if avg_sentence_length < 25 else "very_poor"

return {
    # ... existing returns ...
    "uppercase_ratio": uppercase_ratio,
    "exclamation_count": exclamation_count,
    "repeated_words": repeated_words,
    "suspicious_numbers": suspicious_numbers,
    "grammar_quality": grammar_quality,
    "readability": readability,
}
```

---

### 5. Report Order Is Wrong (HIGH)
**File:** `backend.py:1757-1957`

Current order puts summary in the middle. Should be first.

**Quick Fix:**
In `agent_report_generation()`, reorder the JSON output:
```json
{
    "id": "...",
    "timestamp": "...",
    "content_type": "...",
    "trust_score": ...,
    "confidence": ...,
    "risk_level": "...",
    "verdict": "...",
    "summary": "...",           // FIRST
    "content_analysis": "...",  // SECOND
    "source_analysis": "...",   // THIRD
    "credibility_factors": {},  // FOURTH
    "key_findings": [],         // FIFTH
    "claims": [],               // SIXTH
    "risk_indicators": [],      // SEVENTH
    "score_explanation": "...", // EIGHTH
    "reasoning": "...",         // NINTH
    "final_conclusion": "...",  // TENTH
    "recommendations": [],      // ELEVENTH
    "disclaimer": "..."         // LAST
}
```

---

## Security Fixes Needed

### XSS Vulnerability
**File:** `frontend.py` (27 locations)

User content injected into HTML without escaping.

**Quick Fix:**
Add `import html` at top of `frontend.py`, then use `html.escape()` on all user content.

---

### SSRF Risk
**File:** `backend.py:545-572`

No validation of target URLs.

**Quick Fix:**
Add before `requests.get()`:
```python
import ipaddress
from urllib.parse import urlparse

parsed = urlparse(url)
hostname = parsed.hostname or ""
try:
    ip = ipaddress.ip_address(hostname)
    if ip.is_private or ip.is_loopback or ip.is_link_local:
        return {"error": "Private URLs not allowed"}
except ValueError:
    pass  # Not an IP, continue
```

---

### API Key Exposed
**File:** `.env`

**Quick Fix:**
1. Create `.gitignore` file with `.env` in it
2. Replace real key with placeholder in `.env`

---

## Report Content Issues

### Summary Should Include:
1. What the content is about
2. Source credibility assessment
3. Main positive findings
4. Main negative findings
5. Overall recommendation

### Key Points Should Prioritize:
1. Source credibility (first finding)
2. Domain reputation (second finding)
3. Top 3 positive/negative factors

---

## Files to Edit (In Order)

1. `gemini_evidence.py` - Fix bool_value() and claim loop
2. `backend.py` - Fix verdict, add missing computations, reorder report
3. `app.py` - Use backend verdict, fix progress bar
4. `frontend.py` - Add HTML escaping
5. `.gitignore` - Create and add .env

---

## Testing After Fixes

1. Run analysis on a known trustworthy URL (e.g., https://bbc.com)
   - Should get score 85+
   - Verdict should be "Trustworthy"

2. Run analysis on a known scam URL
   - Should get score <30
   - Verdict should be "Likely Scam"

3. Check report order
   - Summary should be first
   - Disclaimer should be last

4. Check claims
   - Each claim should have different confidence values

---

*Quick reference - See ERROR_REPORT.md for complete details*
