def register(subparsers):
    parser = subparsers.add_parser('calc', help='A simple calculator')
    parser.add_argument('expression', type=str, help='The mathematical expression to evaluate')
    parser.set_defaults(func=calculate)

def calculate(args):
    try:
        # WARNING: eval can be dangerous if used with untrusted input.
        # For this tool, we assume the user is trusted.
        result = eval(args.expression)
        print(result)
    except Exception as e:
        print(f"Error evaluating expression: {e}")
