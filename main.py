import sys


class Example(object):
    def __init__(self, bar):
        if bar:
            bar += 1
            bar = bar * bar
            return bar
        else:
            some_string = "foo"
            return (sys.path, some_string)


def main():
    print("Hello from codeit-practice!")


if __name__ == "__main__":
    main()
