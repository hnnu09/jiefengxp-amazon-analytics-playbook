#!/usr/bin/env python3
"""
Amazon Search Terms 250-Byte (UTF-8) Deduplicator & Builder.

Filters out words already indexed in Listing Title/Bullet Points, removes common
English stopwords/articles, deduplicates basic plural variants, and packs remaining
terms strictly within the 250-byte UTF-8 boundary.
"""

from __future__ import annotations

import argparse
import re
from typing import Iterable, List, Set, Tuple

MAX_SEARCH_TERM_BYTES = 250

STOPWORDS: Set[str] = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "at",
    "be",
    "by",
    "for",
    "from",
    "in",
    "into",
    "is",
    "it",
    "of",
    "on",
    "or",
    "that",
    "the",
    "to",
    "with",
}


def tokenize(text: str) -> List[str]:
    """Extract lowercase alphanumeric/accented word tokens preserving order."""
    return re.findall(r"[^\s,;|/\\]+", text.lower())


def normalize_token(token: str) -> str:
    """Strip punctuation edges and perform simple English singularization."""
    cleaned = re.sub(r"^[^\w\u00C0-\u024F]+|[^\w\u00C0-\u024F]+$", "", token)
    if len(cleaned) > 3 and cleaned.endswith("ies"):
        return cleaned[:-3] + "y"
    if len(cleaned) > 3 and cleaned.endswith("es") and not cleaned.endswith(("ses", "xes", "zes")):
        return cleaned[:-2]
    if len(cleaned) > 3 and cleaned.endswith("s") and not cleaned.endswith("ss"):
        return cleaned[:-1]
    return cleaned


def build_search_terms(
    listing_text: str,
    candidate_keywords: Iterable[str],
    max_bytes: int = MAX_SEARCH_TERM_BYTES,
) -> Tuple[str, int, List[str]]:
    """
    Pack incremental keyword tokens within UTF-8 byte budget.

    Returns:
        (packed_string, byte_length, skipped_tokens)
    """
    existing_roots: Set[str] = set()
    for tok in tokenize(listing_text):
        norm = normalize_token(tok)
        if norm:
            existing_roots.add(norm)

    seen_roots: Set[str] = set(existing_roots)
    selected: List[str] = []
    skipped: List[str] = []
    current_bytes = 0

    for phrase in candidate_keywords:
        for raw_tok in tokenize(phrase):
            cleaned = re.sub(r"^[^\w\u00C0-\u024F]+|[^\w\u00C0-\u024F]+$", "", raw_tok)
            if not cleaned or cleaned in STOPWORDS:
                continue
            root = normalize_token(cleaned)
            if not root or root in seen_roots:
                continue

            token_bytes = len(cleaned.encode("utf-8"))
            sep_bytes = 1 if selected else 0
            if current_bytes + sep_bytes + token_bytes <= max_bytes:
                selected.append(cleaned)
                seen_roots.add(root)
                current_bytes += sep_bytes + token_bytes
            else:
                skipped.append(cleaned)

    packed = " ".join(selected)
    return packed, len(packed.encode("utf-8")), skipped


def run_self_test() -> None:
    """Verify UTF-8 multi-byte boundary, stopword filtering, and deduplication."""
    listing = "Non Slip Yoga Mat Thick Exercise Fitness Mat with Carrying Strap"
    keywords = [
        "yoga mats",
        "pilates mat for women",
        "workout pad",
        "home gym flooring",
        "stretching rug",
        "tpe eco training cushion",
        "gymnastikmatte für zuhause",
    ]
    packed, byte_len, skipped = build_search_terms(listing, keywords)
    assert byte_len <= MAX_SEARCH_TERM_BYTES, f"Exceeded byte limit: {byte_len}"
    assert "yoga" not in packed.split(), "Duplicate listing root 'yoga' should be excluded"
    assert "mats" not in packed.split(), "Plural form 'mats' should be excluded"
    assert "for" not in packed.split(), "Stopword 'for' should be excluded"
    assert "pilates" in packed.split(), "New root 'pilates' should be preserved"
    assert "für" in packed.split(), "UTF-8 accented word should be preserved when within budget"

    # Multi-byte UTF-8 boundary check: 'ä' takes 2 bytes in UTF-8.
    dense_list = ["übungen"] * 60
    dense_packed, dense_bytes, _ = build_search_terms("", [" ".join([f"w{i}ä" for i in range(60)])])
    assert dense_bytes <= MAX_SEARCH_TERM_BYTES, f"Dense UTF-8 exceeded limit: {dense_bytes}"
    assert len(dense_packed.encode("utf-8")) == dense_bytes
    print(f"SELF-TEST PASSED: packed='{packed}' ({byte_len}/250 Bytes), skipped={skipped}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Pack incremental Amazon Search Terms strictly within UTF-8 250 Bytes."
    )
    parser.add_argument("--listing", default="", help="Title + Bullet Points text already indexed")
    parser.add_argument(
        "--keywords",
        default="",
        help="Comma-separated candidate keywords sorted by priority",
    )
    parser.add_argument("--self-test", action="store_true", help="Run built-in unit checks")
    args = parser.parse_args()

    if args.self_test:
        run_self_test()
        return

    kw_list = [k.strip() for k in args.keywords.split(",") if k.strip()]
    packed, byte_len, skipped = build_search_terms(args.listing, kw_list)
    print(f"Search Terms ({byte_len} / {MAX_SEARCH_TERM_BYTES} Bytes):")
    print(packed)
    if skipped:
        print(f"Skipped due to 250-byte cap: {', '.join(skipped)}")


if __name__ == "__main__":
    main()
