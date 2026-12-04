# MCA Lab S1

A collection of practical programs and lab exercises for **Master of Computer Applications (MCA) – Semester 1**. This repository brings together Python programming exercises and C implementations of core data structures and algorithms in one place.

The goal is to keep the programs organised, easy to find, and useful for lab practice, revision, and understanding the fundamentals through code.

**Repository:** [Midhun777/mca-lab-s1](https://github.com/Midhun777/mca-lab-s1)

---

## Repository contents

```text
mca-lab-s1/
├── DS/
│   ├── 01_Arrays/
│   ├── 02_Sorting/
│   ├── 03_Stacks_and_Queues/
│   ├── 04_Linked_Lists/
│   ├── 05_Set_Operations/
│   └── 06_Graph_Algorithms/
│
└── python/
    ├── 01_*.py ... 35_*.py
    └── graphics/
        ├── circle.py
        ├── rectangle.py
        ├── import_star_example.py
        └── _3D_graphics/
            ├── cuboid.py
            └── sphere.py
```

## 1. Data Structures and Algorithms (C)

The `DS/` directory contains C programs grouped by topic.

| Folder | Programs / concepts |
|---|---|
| `01_Arrays` | Array sum, linear search |
| `02_Sorting` | Bubble sort, merging two sorted arrays |
| `03_Stacks_and_Queues` | Stack using array, stack using singly linked list, circular queue using array, queue using singly linked list |
| `04_Linked_Lists` | Singly linked list, doubly linked list |
| `05_Set_Operations` | Set operations, disjoint-set operations |
| `06_Graph_Algorithms` | Breadth-first search (BFS), depth-first search (DFS), topological sort, Prim's algorithm, Kruskal's algorithm |

These exercises cover common data-structure operations and introductory algorithms, including searching, sorting, linear data structures, sets, graph traversal, and minimum spanning trees.

## 2. Python programming

The `python/` directory contains numbered Python exercises, arranged in a learning-friendly sequence.

| Files | Topics covered |
|---|---|
| `01_leap_year.py` – `02d_ordinal_values.py` | Conditional logic, list processing, squares, vowels, ordinal values |
| `03_word_occurrences.py` – `08_exchange_first_last_characters.py` | Word and character processing, filtering, list comparison, string manipulation |
| `09_area_of_circle.py` – `17_merge_two_dictionaries.py` | Basic calculations, largest of three, filename extensions, list operations, dictionary sorting and merging |
| `18_gcd.py` – `24_pyramid.py` | GCD, removing even numbers, factorial, Fibonacci series, list sum, number filtering, patterns |
| `25_character_frequency.py` – `30_area_using_lambda.py` | Character frequency, string operations, longest word, patterns, factors, lambda expressions |
| `31_builtin_packages.py` – `32_packages_and_subpackages.py` | Python modules, packages, subpackages, and imports |
| `33_rectangle_class.py` – `35_rectangle_operator_overloading.py` | Classes and objects, constructors, bank-account methods, operator overloading |

### Python graphics package

The `python/graphics/` package contains small examples for practising custom modules and package imports:

- `circle.py` – circle-related calculation module
- `rectangle.py` – rectangle-related calculation module
- `import_star_example.py` – import example
- `_3D_graphics/cuboid.py` – cuboid-related calculation module
- `_3D_graphics/sphere.py` – sphere-related calculation module

## 3. Running the programs

### Requirements

- Python 3 for the Python exercises
- A C compiler such as GCC for the Data Structures programs
- A terminal or an editor such as Visual Studio Code

### Run a Python program

From the repository root:

```bash
python python/20_factorial.py
```

Replace the filename with the exercise you want to run. On systems where the command is `python3`, use:

```bash
python3 python/20_factorial.py
```

### Compile and run a C program

For example, to compile and run the array-sum program:

```bash
gcc DS/01_Arrays/array_sum.c -o array_sum
./array_sum
```

On Windows, run the generated executable with:

```powershell
.\array_sum.exe
```

Change the source-file path and output name to run another C exercise.

### Import examples from the Python package

Run package examples from the repository root so that Python can resolve the `python` package directory. For example:

```bash
python -m python.graphics.import_star_example
```

## 4. How to use this repository

1. Open the topic folder you want to practise.
2. Read the source code and identify the input, processing steps, and output.
3. Run the program with sample values.
4. Change the input and observe how the result changes.
5. Practise writing the logic without looking at the solution.

The programs are intended as learning and lab-practice material. Check the input assumptions and compiler/interpreter output when adapting an exercise.

## 5. Learning areas

- Python fundamentals: variables, input/output, conditions, loops, strings, lists, and dictionaries
- Problem solving: searching, sorting, counting, filtering, and numerical problems
- Python concepts: functions, lambda expressions, modules, packages, classes, and operator overloading
- Data structures: arrays, stacks, queues, linked lists, and disjoint sets
- Algorithms: BFS, DFS, topological sorting, Prim's algorithm, and Kruskal's algorithm

---

## Author

**Midhun Mathew**  
MCA Student | Computer Science

- GitHub: [@Midhun777](https://github.com/Midhun777)
- Repository: [mca-lab-s1](https://github.com/Midhun777/mca-lab-s1)

---

*Built and maintained as a semester-wise MCA lab practice repository. More exercises and improvements can be added as the coursework progresses.*
