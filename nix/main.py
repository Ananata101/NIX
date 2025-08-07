import os
import sys
import argparse
import importlib.util

def main():
    parser = argparse.ArgumentParser(
        description="NIX - The tool that does everything."
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    load_plugins(subparsers)

    if len(sys.argv) == 1:
        # No command was provided, so we'll print the welcome message and help.
        print("Welcome to NIX, the tool that does everything!")
        parser.print_help()
        sys.exit(0)

    args = parser.parse_args()

    if hasattr(args, 'func'):
        args.func(args)
    else:
        # This can happen if a command is not recognized
        # or if a command is entered without a subcommand that requires one.
        print(f"Command '{args.command}' not found or requires a subcommand.")
        parser.print_help()


def load_plugins(subparsers):
    plugins_dir = os.path.join(os.path.dirname(__file__), '..', 'plugins')
    if not os.path.isdir(plugins_dir):
        return

    for filename in os.listdir(plugins_dir):
        if filename.endswith('.py') and not filename.startswith('__'):
            plugin_name = filename[:-3]
            spec = importlib.util.spec_from_file_location(
                plugin_name, os.path.join(plugins_dir, filename)
            )
            plugin_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(plugin_module)

            if hasattr(plugin_module, 'register'):
                plugin_module.register(subparsers)

if __name__ == "__main__":
    main()
