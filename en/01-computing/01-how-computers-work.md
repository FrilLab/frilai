# How computers work

[한국어](../../ko/01-computing/01-how-computers-work.md) · **English**

← 00-05 How to use this book · [Part 01](README.md) · [01-02 Number representation →](02-number-representation.md)

## Learning objectives

After this chapter you will be able to:

- name the main parts of a computer and say what each one does
- trace the fetch–decode–execute cycle for a very small program by hand
- order registers, cache, main memory and storage by speed and size, and estimate an average access time
- explain the difference between a program and a process
- explain what an operating system does when several programs run at once

## Prerequisites

- [00-01 What is artificial intelligence?](../00-orientation/01-what-is-ai.md)
- [00-02 How does a machine learn?](../00-orientation/02-how-machines-learn.md) (running a Python script, loops and functions)

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer that runs Python; a central processing unit (CPU) only | About 30 minutes of reading; each program runs in under a second | Python only. No packages and no data |

Use Python 3.10 or later. If you need to install it, follow [the 00-02 setup steps](../00-orientation/02-how-machines-learn.md#install-python-only-if-needed).

## Motivation and intuition

Training and running an AI model means doing a very large amount of arithmetic on a very large amount of data. How fast that goes depends on where the data is, how it gets to the part that calculates, and what else the computer is doing. You do not need to design hardware, but a simple mental picture helps you understand why one program is slow and another is fast.

Picture a cook in a kitchen:

- The cook does the actual work. This is like the **processor**.
- The cook's hands hold what is being worked on right now. These are like **registers**.
- The counter holds the ingredients for this dish. It is like **memory**.
- The storeroom holds much more, but a trip there takes time. It is like **storage**.
- The kitchen manager decides who uses which space and when. This is like the **operating system**.

The picture is not exact, but it shows the central trade-off: places that are close are small, and places that are large are far away.

## Key terms

- central processing unit (CPU)
- register
- cache
- main memory (random access memory, RAM)
- storage
- memory hierarchy
- instruction
- core
- operating system (OS)
- process

## Concepts and definitions

### The parts of a computer

> **Definition: central processing unit (CPU)**
> The CPU is the part of a computer that carries out the instructions of a program. It contains a control unit, which decides what to do next, and a processing unit, which calculates and has a few registers (Matthews et al., 2020).

> **Definition: instruction**
> An instruction is one small step that the CPU can carry out, such as "load this value", "add these two values" or "store this result".

> **Definition: register**
> A register is a very small, very fast storage place inside the CPU.

> **Definition: main memory**
> Main memory, usually called RAM (random access memory), holds the instructions and data of running programs. The CPU can read and write any location in it by its **address**, a number that identifies the location (Matthews et al., 2020).

> **Definition: storage**
> Storage, such as a solid-state drive (SSD) or a hard disk, keeps data when the power is off. The CPU cannot work on data there directly: the data is first copied into memory (Matthews et al., 2020). RAM, in contrast, loses its contents when the power goes away (Arpaci-Dusseau and Arpaci-Dusseau, n.d.).

A widely used description of this design is the **von Neumann architecture**: a processing unit, a control unit, a memory that holds both program and data, input and output (Matthews et al., 2020). The parts are connected by wires called **buses**.

```mermaid
flowchart LR
  subgraph CPU
    CU["Control unit"]
    PU["Processing unit and registers"]
  end
  IN["Input"] --> MEM["Main memory (RAM)"]
  MEM <--> CPU
  MEM --> OUT["Output"]
  STO["Storage (SSD, disk)"] <--> MEM
```

**Text description of the diagram:** Input brings data into main memory. Main memory exchanges instructions and data with the CPU, which consists of a control unit and a processing unit with registers. Results go from memory to output. Storage copies data to and from memory.

### The fetch–decode–execute cycle

The CPU repeats the same steps again and again (Matthews et al., 2020):

1. **Fetch:** read the next instruction from memory. A register called the **program counter** holds its address.
2. **Decode:** work out what the instruction asks for.
3. **Execute:** do it, for example add two numbers.
4. **Store:** write the result where the instruction says.

A clock paces these steps. A clock speed of 3 gigahertz (GHz) means 3 billion clock cycles per second.

> **Simplification:** We treat one instruction as finishing before the next one starts. Real CPUs overlap the steps of many instructions (pipelining) and may run several at once. That changes the speed, not the result that a program should give. How pipelining works is outside the scope of this book.

### The memory hierarchy

No single kind of memory is both very fast and very large at a reasonable cost. So a computer combines several, arranged as a **memory hierarchy** (Matthews et al., 2020).

> **Definition: cache**
> A cache is a small, fast memory that keeps copies of data from a slower, larger memory, so that repeated or nearby accesses are faster.

The table gives rough figures that Matthews et al. (2020) report for a typical workstation of 2020. Your computer will differ.

| Level | Typical size | Rough latency (time to get the data) |
|---|---|---|
| Register | 4–8 bytes each | under 1 ns |
| CPU cache | 1–32 megabytes | 5 ns |
| Main memory | 4–64 gigabytes | 100 ns |
| SSD (flash) | 0.5–2 terabytes | 0.1–1 ms |
| Hard disk | 0.5–10 terabytes | 5–10 ms |

1 nanosecond (ns) is one billionth of a second, and 1 millisecond (ms) is 1,000,000 ns.

Caches work because of **locality** (Matthews et al., 2020):

- **Temporal locality:** data used recently is likely to be used again soon.
- **Spatial locality:** data close in address to recently used data is likely to be used soon.

A loop that walks through a list in order has good locality. Jumping around a huge list at random does not.

### The operating system and processes

> **Definition: operating system (OS)**
> The operating system is the software that manages the hardware and shares it among programs. Windows, macOS and Linux are examples (Matthews et al., 2020).

> **Definition: program and process**
> A program is a set of instructions kept in storage. A process is a program that is running: its instructions and data in memory, together with its current state, such as register values (Arpaci-Dusseau and Arpaci-Dusseau, n.d.; Matthews et al., 2020).

If you start the same program twice, you get two processes. Each one has its own view of memory, and the OS keeps one process from reading or changing another's memory directly (Matthews et al., 2020).

There are usually far more processes than CPU cores. (A **core** is one unit inside the processor that can run instructions on its own.) The OS lets processes take turns so quickly that they seem to run at the same time. This is called **time sharing** (Arpaci-Dusseau and Arpaci-Dusseau, n.d.). A process is in one of three basic states:

| State | Meaning |
|---|---|
| Running | It is executing instructions on a CPU |
| Ready | It could run, but the OS has not chosen it at this moment |
| Blocked | It is waiting for something, such as data from a disk |

While one process is blocked, the OS can give the CPU to another one, so the CPU does not sit idle (Arpaci-Dusseau and Arpaci-Dusseau, n.d.).

## Mathematical foundations

A cache is useful only if the CPU often finds what it needs there. Finding it is called a **hit**, and not finding it is a **miss**. Let $h$ be the fraction of accesses that are hits, $t_c$ the cache latency and $t_m$ the memory latency. The average access time is

$$
t_{\text{avg}} = h t_c + (1 - h) t_m
$$

In words: the share of accesses that hit cost the cache time, and the rest cost the memory time.

> **Simplification:** A real miss also costs the time to check the cache, computers have several cache levels, and data moves in blocks, not single values. Chapter 01-04 looks further at moving data.

With $t_c = 5$ ns and $t_m = 100$ ns:

| Hit fraction $h$ | Average time |
|---|---|
| 0 | 100 ns |
| 0.9 | 0.9 × 5 + 0.1 × 100 = 14.5 ns |
| 0.99 | 0.99 × 5 + 0.01 × 100 = 5.95 ns |

## Step by step

### A feel for the scale

Suppose 1 ns lasted 1 second. Using the rough figures above:

- a register access takes about a second or less
- a cache access takes 5 seconds
- a memory access takes 100 seconds
- an SSD access of 0.1 ms takes 100,000 seconds, more than a day
- a hard disk access of 5 ms takes 5,000,000 seconds, about 58 days

This is why programs try to keep the data they are using close to the CPU.

### A four-instruction program

Our toy computer has one register and a memory of numbered places. The program adds the numbers at addresses 5 and 6 and stores the sum at address 7.

| Address | Content |
|---|---|
| 0 | LOAD 5 |
| 1 | ADD 6 |
| 2 | STORE 7 |
| 3 | HALT |
| 5 | 20 |
| 6 | 22 |
| 7 | 0 |

| Program counter | Instruction | Register afterwards | Address 7 afterwards |
|---|---|---|---|
| 0 | LOAD 5 | 20 | 0 |
| 1 | ADD 6 | 42 | 0 |
| 2 | STORE 7 | 42 | 42 |
| 3 | HALT | 42 | 42 |

## Implementation from first principles

> **Note:** The programs use some Python that 00-02 does not teach. If you have not studied Part 02 (Programming Fundamentals, starting at 02-01 Python basics), run each program and compare what it prints with the expected output. You do not need to master `import`, `with`, `subprocess` or `pathlib` yet.

### A toy CPU

Save this as `toy_cpu.py` and run it with `python3 toy_cpu.py` (on Windows, `py toy_cpu.py`). It does what the table above does.

```python
# One list is the memory. It holds the program and the data.
memory = [
    ("LOAD", 5),   # address 0
    ("ADD", 6),    # address 1
    ("STORE", 7),  # address 2
    ("HALT", 0),   # address 3
    None,          # address 4: not used
    20,            # address 5: data
    22,            # address 6: data
    0,             # address 7: the result goes here
]

program_counter = 0  # address of the next instruction
register = 0         # one small storage place inside the CPU

while True:
    operation, address = memory[program_counter]  # fetch and decode
    program_counter = program_counter + 1

    if operation == "LOAD":  # execute
        register = memory[address]
    elif operation == "ADD":
        register = register + memory[address]
    elif operation == "STORE":
        memory[address] = register
    elif operation == "HALT":
        break

    print(operation, address, "-> register", register)

print("memory[7] =", memory[7])
```

**Expected output**

```text
LOAD 5 -> register 20
ADD 6 -> register 42
STORE 7 -> register 42
memory[7] = 42
```

`while True:` repeats until `break`. `if` and `elif` choose what to do. Notice that the program and its data are in the same list, as in the von Neumann design. Real instructions are stored as bits; chapter 01-02 shows how numbers become bits.

### Processes and storage

This program starts other Python processes and then uses a file. Save it as `process_and_file.py`.

```python
import subprocess
import sys
import tempfile
from pathlib import Path

count = 1  # lives in the memory of this process

# A second Python process runs this small program
child_code = "count = 100; print('child count', count)"
result = subprocess.run(
    [sys.executable, "-c", child_code],
    capture_output=True,
    text=True,
    check=True,
)
print(result.stdout.strip())
print("parent count", count)  # the child could not change it

# A file lives in storage, outside any one process
with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "count.txt"
    path.write_text("100", encoding="utf-8")
    reader_code = "import sys; print(open(sys.argv[1], encoding='utf-8').read())"
    result = subprocess.run(
        [sys.executable, "-c", reader_code, str(path)],
        capture_output=True,
        text=True,
        check=True,
    )
    print("another process read", result.stdout.strip())

print("file still exists?", path.exists())  # the folder was deleted
```

**Expected output**

```text
child count 100
parent count 1
another process read 100
file still exists? False
```

- `subprocess.run` starts a new process and waits for it to finish. `sys.executable` is the Python interpreter that is running your script.
- The child has its own `count`. The parent's `count` stays 1.
- To pass information between these processes, we printed it or wrote it to a file. The temporary folder, and the file in it, are deleted at the end of the `with` block.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| "I saved it, so it is in memory" | Memory and storage are mixed up | RAM holds running programs; storage keeps files after power off |
| Unsaved work is lost when the power fails | The data was only in RAM | Save to storage |
| A computer with a faster clock is assumed to run every program faster | Time spent waiting for data is ignored | Also consider cache, memory and storage access |
| A change made in one process is expected to appear in another | Processes have separate memory | Pass data explicitly, for example through a file or the output |

## Summary

- The CPU fetches, decodes and executes instructions, one step after another in our simple model.
- Memory holds running programs and their data; storage keeps data without power.
- The memory hierarchy trades speed for size. Caches help when accesses have locality.
- A process is a running program with its own view of memory.
- The operating system shares the hardware among processes and switches between them.

## Exercises

1. ★ Which of these keeps its contents when the power is off: registers, cache, RAM, SSD? What is the difference between a program and a process?
2. ★★ In `toy_cpu.py`, change the instruction at address 0 to `("LOAD", 6)`. Predict `memory[7]`, then run the program.
3. ★★ A cache takes 5 ns and memory 100 ns. What is the average access time if $h = 0.8$? How many times faster is this than using memory every time?
4. ★★★ Add a `SUB` instruction (register minus the value at an address) to the toy CPU. Write a program that stores 22 − 20 at address 7.

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

Only the SSD keeps its contents. A program is a set of instructions kept in storage; a process is a program that is running, with its data in memory and its current state.

</details>

<details markdown="1">
<summary>Solution 2</summary>

The register first gets 22 and then adds 22, so `memory[7]` is 44.

</details>

<details markdown="1">
<summary>Solution 3</summary>

0.8 × 5 + 0.2 × 100 = 4 + 20 = 24 ns. Compared with 100 ns, that is about 4.2 times faster.

</details>

<details markdown="1">
<summary>Solution 4</summary>

Add these lines next to the other `elif` branches:

```text
    elif operation == "SUB":
        register = register - memory[address]
```

Then use `("LOAD", 6)` at address 0, `("SUB", 5)` at address 1 and keep `("STORE", 7)`. The program ends with `memory[7] = 2`.

</details>

## References

- Arpaci-Dusseau, R. H., and Arpaci-Dusseau, A. C. (n.d.). *Operating systems: Three easy pieces*, version 1.10. https://pages.cs.wisc.edu/~remzi/OSTEP/intro.pdf · https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261202095958/https://pages.cs.wisc.edu/~remzi/OSTEP/intro.pdf) · [archived copy](https://web.archive.org/web/20261207143644/https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf)
  - Supports: volatility of DRAM (Ch. 2, Sec. 2.4); the process as a running program, time sharing and process states (Ch. 4, introduction and Secs. 4.1 and 4.4).
- Matthews, S. J., Newhall, T., and Webb, K. C. (2020). *Dive into systems*. Dive into Systems, LLC. https://diveintosystems.org/book/index.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20260310083111/https://diveintosystems.org/book/index.html)
  - Supports: the von Neumann architecture and the instruction cycle (Sec. 5.2); the memory hierarchy and storage devices, with latency and size figures (Sec. 11.1; Sec. 11.2, Tables 1 and 2); locality (Sec. 11.3); the operating system (Ch. 13, introduction) and processes (Sec. 13.2).

## Related chapters

- [00-02 How does a machine learn?](../00-orientation/02-how-machines-learn.md)
- [01-02 Number representation](02-number-representation.md)
- [01-03 Parallelism and accelerators](03-parallelism-and-accelerators.md)
- [01-04 Memory and bandwidth](04-memory-and-bandwidth.md)

← 00-05 How to use this book · [Part 01](README.md) · [01-02 Number representation →](02-number-representation.md)
