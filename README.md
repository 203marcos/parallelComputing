# Parallel and Concurrent Computing Project - AV2

**Overview:**  
This project demonstrates the concepts of concurrency and parallelism using Python, applying the Foster methodology. The objective is to compare the performance of a sequential and a parallel version of a computational task.

---

## Description

The implemented program calculates all prime numbers up to a given limit (**N**).  
Two versions were created:

- **Serial version:** Executes the entire calculation in a single process.
- **Parallel version:** Divides the range into smaller blocks and distributes them across multiple CPU cores using the `multiprocessing` library.

---

## Foster Methodology Applied

- **Decomposition:** The main problem (finding primes) is divided into independent subproblems.
- **Communication:** Each process works independently without shared data.
- **Agglomeration:** Results are combined at the end of the execution.
- **Mapping:** Tasks are assigned to available CPU cores.

---

## Results

The parallel version achieved a significant speedup compared to the serial one, showing the benefits of using multiple cores for independent computations.

---

## Technical Details

- **Language:** Python 3
- **Libraries used:** `multiprocessing`, `math`, `time`

---

## Author

- **Marcos Dias**
- **Course:** Computer Science - UNIFOR
