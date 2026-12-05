#ifndef PRIORITYQUEUE_H
#define PRIORITYQUEUE_H

#include "Ticket.h"

// Priority Queue ADT implemented as a sorted singly linked list.
// Order: lower priority number first; ties broken by lower arrivalOrder.
class PriorityQueue {
public:
    PriorityQueue();
    ~PriorityQueue();

    // Copying is disabled to avoid shallow-copy / double-free problems.
    PriorityQueue(const PriorityQueue&) = delete;
    PriorityQueue& operator=(const PriorityQueue&) = delete;

    void enqueue(const Ticket& t);          // O(n) sorted insert
    bool dequeue(Ticket& out);              // O(1) remove head; false if empty
    bool peek(Ticket& out) const;           // O(1) read head; false if empty
    bool isEmpty() const;                   // O(1)
    int  size() const;                      // O(1)

    bool removeById(int id, Ticket& out);   // O(n) unlink ticket with this ID
    bool findById(int id, Ticket& out) const; // O(n) copy of ticket if found

    int  countWithPriority(int p) const;    // O(n) tickets waiting at level p

    // Visit every ticket in priority order (used for "view all").
    void forEach(void (*visit)(const Ticket&)) const;

private:
    struct Node {
        Ticket data;
        Node*  next;
        explicit Node(const Ticket& t) : data(t), next(nullptr) {}
    };

    // true if a should be served before b
    static bool before(const Ticket& a, const Ticket& b);

    Node* head;
    int   count;
};

#endif
