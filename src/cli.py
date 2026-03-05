import argparse
import sys

from .lib import generate


def parse_args(args=None):
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        prog="password-gen",
        description="Generate a random password."
    )
    
    parser.add_argument(
        "-l", "--length",
        type=int,
        default=12,
        help="Password length in characters (default: 12, max: 10000)"
    )
    
    parser.add_argument(
        "-s", "--special",
        action="store_true",
        help="Include special characters in password"
    )
    
    parser.add_argument(
        "--no-letters",
        action="store_true",
        help="Exclude letters from password"
    )
    
    parser.add_argument(
        "--no-digits",
        action="store_true",
        help="Exclude digits from password"
    )
    
    parser.add_argument(
        "-v", "--version",
        action="version",
        version=f"password-generator {__version__}"
    )
    
    parsed_args = parser.parse_args(args)
    
    # Convert to PasswordRequest
    request = PasswordRequest(
        length=parsed_args.length,
        include_letters=not parsed_args.no_letters,
        include_digits=not parsed_args.no_digits,
        include_special=parsed_args.special
    )
    
    return request


def main():
    """Main entry point for the CLI."""
    try:
        request = parse_args()
        password = generate(request)
        print(password.value)
        sys.exit(0)
    except SystemExit as e:
        # Argparse errors (invalid options, non-numeric length) cause SystemExit
        # Re-raise to maintain exit code 2
        raise
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(2)
    except Exception as e:
        print(f"Error: Failed to generate password. Please try again.", file=sys.stderr)
        sys.exit(1)