import argparse

from leads import filters, store


def main() -> None:
	parser = argparse.ArgumentParser(prog="leads")
	sub = parser.add_subparsers(dest="command", required=True)
	listing = sub.add_parser("list")
	listing.add_argument("--min-score", type=float, default=0)
	args = parser.parse_args()
	for company in filters.by_min_score(store.load(), args.min_score):
		print(f"{company['name']:<30} {company['score']}")


main()
