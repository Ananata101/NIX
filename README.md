# NIX - The Tool That Does Everything

NIX is a powerful and extensible command-line tool designed to be your Swiss Army knife for the terminal. It has a plugin-based architecture that allows you to easily add new commands to it.

## Installation

To run NIX, you need Python 3. You can run the tool directly from the repository:

```bash
python3 nix/main.py <command>
```

## Usage

NIX comes with a few built-in plugins:

### `calc`

A simple calculator.

```bash
python3 nix/main.py calc "2 + 2"
# Output: 4
```

```bash
python3 nix/main.py calc "10 * 5 - 3"
# Output: 47
```

### `info`

Displays system information.

```bash
python3 nix/main.py info
# Output:
# System Information:
#   System: Linux
#   Node Name: ...
#   ...
```

## Extending NIX with Plugins

You can easily extend NIX by creating your own plugins.

1.  Create a new Python file in the `plugins/` directory (e.g., `my_plugin.py`).
2.  In your plugin file, define a `register` function that takes a `subparsers` object as an argument.
3.  Inside the `register` function, use the `subparsers.add_parser()` method to create your new command.
4.  Set a function to handle your command's logic using `parser.set_defaults(func=your_function)`.

### Example Plugin

Here is an example of a simple "hello world" plugin (`plugins/hello.py`):

```python
# plugins/hello.py

def register(subparsers):
    parser = subparsers.add_parser('hello', help='Prints a greeting')
    parser.add_argument('--name', type=str, default='World', help='The name to greet')
    parser.set_defaults(func=greet)

def greet(args):
    print(f"Hello, {args.name}!")
```

Now you can run your new command:

```bash
python3 nix/main.py hello --name "Jules"
# Output: Hello, Jules!
```
