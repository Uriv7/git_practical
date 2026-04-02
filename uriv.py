"""uriv - URI validation and parsing utilities.

This module provides helpers to parse and validate URI strings, plus a
simple command-line interface for quick checks.
"""

from urllib.parse import urlparse
import re

__all__ = ["is_valid_uri", "parse_uri"]


URI_REGEX = re.compile(
	r"^(?:(?P<scheme>[a-z][a-z0-9+.-]*):)?"
	r"(?://(?P<authority>[^/?#]*))?"
	r"(?P<path>[^?#]*)"
	r"(?:\?(?P<query>[^#]*))?"
	r"(?:#(?P<fragment>.*))?$",
	re.IGNORECASE,
)


def parse_uri(uri: str) -> dict:
	"""Parse a URI and return components in a dictionary."""

	if not isinstance(uri, str):
		raise TypeError("uri must be a string")

	parsed = urlparse(uri)
	return {
		"scheme": parsed.scheme,
		"authority": parsed.netloc,
		"path": parsed.path,
		"query": parsed.query,
		"fragment": parsed.fragment,
		"username": parsed.username,
		"password": parsed.password,
		"hostname": parsed.hostname,
		"port": parsed.port,
	}


def is_valid_uri(uri: str) -> bool:
	"""Return True if URI is syntactically valid according to simplistic rules."""

	if not isinstance(uri, str) or not uri.strip():
		return False

	match = URI_REGEX.match(uri.strip())
	if not match:
		return False

	data = match.groupdict()
	scheme = data.get("scheme")

	if scheme and not re.fullmatch(r"[a-z][a-z0-9+.-]*", scheme, re.IGNORECASE):
		return False

	return True


def main() -> None:
	import argparse

	parser = argparse.ArgumentParser(description="Validate and parse URIs")
	parser.add_argument("uri", help="URI to validate/parse")
	parser.add_argument("--show", action="store_true", help="Show parsed components")
	args = parser.parse_args()

	valid = is_valid_uri(args.uri)
	print(f"valid={valid}")

	if args.show and valid:
		from json import dumps

		print(dumps(parse_uri(args.uri), indent=2, sort_keys=True))


if __name__ == "__main__":
	main()

