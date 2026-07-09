import argparse


#
def parse_args():
    """
    Does XYZ.
    Args: XYZ
    Returns: XYZ
    """

    #
    parser = argparse.ArgumentParser(description="LLM Inbox Cleaner")

    #
    parser.add_argument(
        "--dry",
        action="store_true",
        help="Run without modifying Gmail",
    )

    #
    parser.add_argument(
        "--provider",
        choices=["local", "openai"],
        help="Override LLM provider",
    )

    #
    parser.add_argument(
        "--model",
        help="Override LLM model",
    )

    #
    parser.add_argument(
        "--limit",
        type=int,
        help="Override email processing limit",
    )

    #
    parser.add_argument(
        "--archive",
        action="store_true",
        help="Enable archiving of labeled emails",
    )

    return parser.parse_args()
