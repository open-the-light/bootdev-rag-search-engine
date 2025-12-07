#!/usr/bin/env python3

import argparse
import json

def search(query: str) -> None:
    with open('./data/movies.json', 'r', encoding='utf-8') as f:
        movies_dict = json.load(f)
    
    i = 1
    for movie in movies_dict["movies"]:
        q = query.lower()
        t = movie["title"]
        if (q in t.lower()):
            print(f"{i}. {movie["title"]}")
            i += 1
        if i > 5:
            break

def main() -> None:
    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    search_parser = subparsers.add_parser("search", help="Search movies using BM25")
    search_parser.add_argument("query", type=str, help="Search query")

    args = parser.parse_args()

    match args.command:
        case "search":
            print(f"Searching for: {args.query}")
            search(args.query)
        case _:
            parser.print_help()


if __name__ == "__main__":
    main()