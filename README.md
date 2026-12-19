# TIck_Queue

# Customer Support Ticket System

A terminal-based C++ help-desk program built on a **Priority Queue ADT**. Support tickets are stored in order of urgency, so the most urgent customer problem is always handled first. Tickets with the same urgency are served in the order they arrived.

**Author:** Samuel Ogar 
**Course:** 0A-FALL 2026-DATA STRUCTURES SWCP
**Instructor:** /Murtaza Khan 
**GitHub:** https://github.com/samueltabi11/TIck_Queue

---

## Why a Priority Queue?

A regular first-in, first-out queue serves tickets in arrival order. That is wrong for a help desk: a server outage reported at 10:05 should not wait behind a request to change an email address reported at 10:00. A priority queue always removes the highest-priority item first, and a tie-breaker (arrival order) keeps equal-priority tickets fair.

## Features

| Menu option | What it does |
| --- | --- |
| 1. Add ticket | Enter name, description, and urgency (1 to 4); the ticket is inserted in sorted position |
| 2. Resolve next ticket | Removes and shows the most urgent ticket |
| 3. Escalate ticket | Raises a waiting ticket's urgency by one level or to a chosen level |
| 4. View next ticket | Shows the next ticket without removing it |
| 5. View all tickets | Lists all waiting tickets in service order |
| 6. Search by ID | Finds a waiting ticket by its ID |
| 7. Statistics | Total created, waiting, resolved, and waiting count per urgency level |
| 0. Exit | Frees all memory and quits |

**Urgency levels:** 1 = Critical, 2 = High, 3 = Medium, 4 = Low.

Other behaviour:

- Ticket IDs are assigned automatically, starting at 1001.
- Invalid input (letters, out-of-range numbers, empty text) is rejected and re-requested; it never crashes the program.
- Operations on an empty queue show a friendly message.
- An escalated ticket keeps its original arrival order, so it is placed fairly among tickets at its new level.

## Requirements

- A C++ compiler that supports C++11 or later (g++ or clang++)
- A terminal or command prompt
- No external libraries

## Build and Run

From the project folder:

```bash
g++ -std=c++11 -Wall -Wextra -o tickets main.cpp PriorityQueue.cpp
./tickets
```

On Windows, run `tickets.exe` instead of `./tickets`.

## Example

Add three tickets: John (High), Amina (Low), Sara (Critical). Option 5 then shows:

```
ID    Priority    Customer      Description
1003  1-Critical  Sara          Payment page not loading
1001  2-High      John          Cannot log in to account
1002  4-Low       Amina         How do I change my email?
```

Sara's ticket is first even though it was added last.

## Project Structure

| File | Purpose |
| --- | --- |
| `Ticket.h` | The `Ticket` struct, urgency limits, and the `priorityLabel()` helper |
| `PriorityQueue.h` | Declaration of the Priority Queue ADT class |
| `PriorityQueue.cpp` | Implementation: a sorted singly linked list |
| `main.cpp` | Menu loop, input validation, and output formatting |
| `UML_Diagrams.pdf` | Class, sequence, and use case diagrams |
| `flowchart/Flowcharts.pdf` | Flowcharts of the main program flow, add, resolve, and escalate |

## Design Summary

The queue is a **sorted singly linked list**. Tickets are ordered by urgency number (lower first), then by arrival order. The most urgent ticket is always at the head.

| Operation | Time complexity | Reason |
| --- | --- | --- |
| enqueue (add) | O(n) | Walk the list to find the sorted position |
| dequeue (resolve next) | O(1) | The head is the most urgent ticket |
| peek (view next) | O(1) | Read the head |
| findById / removeById | O(n) | Linear search |

Good practice used: private data members, public member functions, a destructor that frees every node, and copying disabled to prevent shallow-copy errors.

## Testing

The program was compiled with `-Wall -Wextra` with no warnings and run in scripted sessions with AddressSanitizer and UndefinedBehaviorSanitizer enabled, with no errors or leaks reported. Cases covered:

- Tickets added in mixed order are served by priority.
- Tickets with equal priority are served in arrival order.
- Escalating a low-priority ticket moves it forward.
- Resolving, viewing, and escalating on an empty queue do not crash.
- Letters, out-of-range urgency values, and unknown IDs are handled safely.

Tested with g++ on Linux.

## Limitations

- Tickets are stored in memory only and are lost when the program exits.
- Insertion and search by ID are O(n), which is fine for classroom-scale use but slows with very large numbers of tickets.
- Single user, terminal only.

## Future Improvements

These are **not implemented** in this version:

- AVL tree (or binary heap) for O(log n) insertion and lookup.
- Saving and loading tickets from a file or database.
- Multiple agents and a graphical or web interface.
