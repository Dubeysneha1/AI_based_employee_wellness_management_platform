import argparse
import json
import time
from backend.app.ai.wellness_assistant import generate_wellness_response

def main():
    parser = argparse.ArgumentParser(description="AuraWellness CLI - Emotion & Recommendation Engine")
    parser.add_argument("--text", type=str, help="Single reflection text to analyze")
    parser.add_argument("--benchmark", type=int, default=0, help="Run batch throughput test on N entries")
    args = parser.parse_args()

    if args.text:
        start = time.perf_counter()
        result = generate_wellness_response(args.text)
        result["latency_ms"] = round((time.perf_counter() - start) * 1000, 2)
        print(json.dumps(result, indent=2))
    elif args.benchmark > 0:
        sample_texts = [
            "I am excited about our sprint launch today!",
            "Feeling overwhelmed with three deadlines tomorrow.",
            "Frustrated by last-minute scope changes.",
            "Grateful for my team helping debug the API.",
            "Exhausted after working late all week."
        ]
        print(f"Running throughput benchmark on {args.benchmark} entries...")
        start = time.perf_counter()
        for i in range(args.benchmark):
            generate_wellness_response(sample_texts[i % len(sample_texts)])
        elapsed = round(time.perf_counter() - start, 2)
        status = "PASS (< 120s target)" if elapsed < 120 else "EXCEEDED TARGET"
        print(f"Processed {args.benchmark} entries in {elapsed} seconds — {status}")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()