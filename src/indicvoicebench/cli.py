"""Command-line interface."""

import argparse

from indicvoicebench.metrics import character_error_rate, word_error_rate


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="indicvoicebench")
    subparsers = parser.add_subparsers(dest="command", required=True)
    score = subparsers.add_parser("score", help="score a reference/hypothesis text pair")
    score.add_argument("--reference", required=True)
    score.add_argument("--hypothesis", required=True)
    score.add_argument("--metric", choices=("wer", "cer"), default="wer")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    metric = word_error_rate if args.metric == "wer" else character_error_rate
    print(f"{args.metric.upper()}: {metric(args.reference, args.hypothesis):.6f}")


if __name__ == "__main__":
    main()
