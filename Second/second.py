def write_grades():
    lines = ["Ali:18\n", "Sara:19.5\n", "Reza:15\n", "Maryam:17\n"]
    try:
        outfile = open('grades.txt', 'w')
        outfile.writelines(lines)
        outfile.close()
    except OSError as e:
        print("Error while writing the file:", e)


def show_names():
    try:
        infile = open('grades.txt', 'r')
        lines = infile.readlines()
        infile.close()
    except FileNotFoundError:
        print("Error: grades.txt was not found.")
    except OSError as e:
        print("Error while reading the file:", e)
    else:
        for line in lines:
            name = line.split(':')[0]
            print(name)


def main():
    write_grades()
    show_names()


if __name__ == '__main__':
    main()