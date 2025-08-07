import platform

def register(subparsers):
    parser = subparsers.add_parser('info', help='Display system information')
    parser.set_defaults(func=display_info)

def display_info(args):
    print("System Information:")
    print(f"  System: {platform.system()}")
    print(f"  Node Name: {platform.node()}")
    print(f"  Release: {platform.release()}")
    print(f"  Version: {platform.version()}")
    print(f"  Machine: {platform.machine()}")
    print(f"  Processor: {platform.processor()}")
