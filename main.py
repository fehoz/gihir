"""gihir: compact text utility for ngram freq (python)"""
import sys

def run(args: list[str]) -> int:
    print("gihir: ngram-freq ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
