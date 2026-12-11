"""Консольна програма: python main.py add ... | python main.py list"""

import argparse
import sys

from requests_store import (
    CHANNELS,
    PRIORITIES,
    create_request,
    load_requests,
    open_requests,
    save_requests,
)

DATA_FILE = "requests.json"


def format_request(request):
    assignee = request.get("assignee") or "не призначено"
    return "{number:<4}{description:<32}{channel:<10}{priority:<10}{status:<10}{assignee}".format(
        **{**request, "assignee": assignee}
    )


def main():
    parser = argparse.ArgumentParser(description="Запити на підтримку вебпорталу")
    commands = parser.add_subparsers(dest="command", required=True)

    add = commands.add_parser("add", help="створити запит")
    add.add_argument("description", help="опис проблеми")
    add.add_argument("--channel", choices=CHANNELS, default="пошта")
    add.add_argument("--priority", choices=PRIORITIES, default="середній")

    commands.add_parser("list", help="показати відкриті запити")
    args = parser.parse_args()

    requests = load_requests(DATA_FILE)
    if args.command == "add":
        try:
            request = create_request(requests, args.description, args.channel, args.priority)
        except ValueError as error:
            sys.exit("Помилка: " + str(error))
        save_requests(DATA_FILE, requests)
        print("Створено запит №" + str(request["number"]))
    else:
        for request in open_requests(requests):
            print(format_request(request))


if __name__ == "__main__":
    main()
