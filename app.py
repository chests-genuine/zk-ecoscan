#!/usr/bin/env python3
import argparse
from textwrap import fill

PROJECTS = {
    "aztec": {
        "name": "Aztec",
        "category": "Privacy-focused zkRollup on Ethereum",
        "tech": [
            "Zero-knowledge proofs",
            "Private programmable rollups",
            "Layer 2 scaling"
        ],
        "website": "https://aztec.network",
        "summary": (
            "Aztec is a privacy-first Layer 2 network for Ethereum that uses "
            "zero-knowledge proofs to enable confidential transactions and "
            "privacy-preserving smart contracts."
        ),
    },
    "zama": {
        "name": "Zama",
        "category": "Cryptography and privacy infrastructure",
        "tech": [
            "Fully Homomorphic Encryption (FHE)",
            "Privacy-preserving smart contracts",
            "Web3 tooling"
        ],
        "website": "https://www.zama.ai",
        "summary": (
            "Zama researches and builds tooling around fully homomorphic "
            "encryption, enabling computations on encrypted data and new "
            "privacy models for Web3 applications."
        ),
    },
    "soundness": {
        "name": "Soundness-inspired tooling",
        "category": "Verification and protocol robustness",
        "tech": [
            "Security-focused design",
            "Formal reasoning mindset",
            "Protocol soundness checks"
        ],
        "website": "https://example.com/soundness",
        "summary": (
            "This category represents tools and research focused on the "
            "soundness of cryptographic protocols, emphasizing correctness, "
            "security proofs, and reliable verification for Web3 systems."
        ),
    },
}

def format_list(items, prefix="- "):
    return "\n".join(f"{prefix}{item}" for item in items)

def wrap(text, width=78, indent=""):
    return fill(text, width=width, initial_indent=indent, subsequent_indent=indent)

def describe_project(key: str) -> str:
    data = PROJECTS[key]
    parts = []
    parts.append(f"Project: {data['name']}")
    parts.append(f"Category: {data['category']}")
    parts.append("Technologies:")
    parts.append(format_list(data["tech"], prefix="  • "))
    parts.append("Website:")
    parts.append(f"  {data['website']}")
    parts.append("Summary:")
    parts.append(wrap(data["summary"], indent="  "))
    return "\n".join(parts)

def list_projects() -> str:
    lines = []
    lines.append("Known Web3 / crypto-privacy projects and themes:")
    for key, data in PROJECTS.items():
        lines.append(f"- {data['name']} ({key}) — {data['category']}")
    lines.append("")
    lines.append("Use the --project flag with one of the keys above to see details.")
    return "\n".join(lines)

def fuzzy_match(query: str) -> str | None:
    q = query.lower().strip()
    if q in PROJECTS:
        return q
    for key, data in PROJECTS.items():
        if q in key.lower():
            return key
        if q in data["name"].lower():
            return key
    return None

def main():
    parser = argparse.ArgumentParser(
        prog="zk_ecoscan",
        description=(
            "Tiny CLI helper to explore a few zk/Web3 privacy projects "
            "like Aztec, Zama, and soundness-focused tooling."
        ),
    )
    parser.add_argument(
        "-p",
        "--project",
        type=str,
        help="Project key or name (e.g. aztec, zama, soundness)",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List all known projects and keys",
    )
    args = parser.parse_args()

    if args.list and not args.project:
        print(list_projects())
        return

    if args.project:
        key = fuzzy_match(args.project)
        if not key:
            print("Unknown project. Try one of:")
            print(list_projects())
            return
        print(describe_project(key))
        print("")
        print("Note: This is an educational snapshot; always verify details from")
        print("the official project documentation before using in production.")
        return

    print("zk-ecoscan: minimal Web3 privacy explorer")
    print("")
    print("Examples:")
    print("  python app.py --list")
    print("  python app.py --project aztec")
    print("  python app.py --project zama")
    print("")
    print(list_projects())

if __name__ == "__main__":
    main()
