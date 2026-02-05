import timeit

line = "ERROR Something bad happened"


def version_in():
    if "ERROR" in line:
        pass
    elif "WARNING" in line:
        pass
    elif "INFO" in line:
        pass


def version_split():
    level = line.split(" ", 1)[0]
    if "ERROR" in level:
        pass
    elif "WARNING" in level:
        pass
    elif "INFO" in level:
        pass


print("in checks", timeit.timeit(version_in, number=1_000_000))
print("split", timeit.timeit(version_split, number=1_000_000))
