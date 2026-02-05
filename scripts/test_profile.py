import cProfile


def main():
    print("hello world")


if __name__ == "__main__":
    cProfile.run("main()")
