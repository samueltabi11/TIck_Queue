#include "PriorityQueue.h"

PriorityQueue::PriorityQueue() : head(nullptr), count(0) {}

PriorityQueue::~PriorityQueue() {
    while (head != nullptr) {
        Node* temp = head;
        head = head->next;
        delete temp;
    }
}

bool PriorityQueue::before(const Ticket& a, const Ticket& b) {
    if (a.priority != b.priority) return a.priority < b.priority;
    return a.arrivalOrder < b.arrivalOrder;
}

void PriorityQueue::enqueue(const Ticket& t) {
    Node* node = new Node(t);

    // Insert at head if list is empty or new ticket outranks the head.
    if (head == nullptr || before(t, head->data)) {
        node->next = head;
        head = node;
    } else {
        Node* cur = head;
        while (cur->next != nullptr && !before(t, cur->next->data)) {
            cur = cur->next;
        }
        node->next = cur->next;
        cur->next = node;
    }
    ++count;
}

bool PriorityQueue::dequeue(Ticket& out) {
    if (head == nullptr) return false;
    Node* temp = head;
    out = temp->data;
    head = head->next;
    delete temp;
    --count;
    return true;
}

bool PriorityQueue::peek(Ticket& out) const {
    if (head == nullptr) return false;
    out = head->data;
    return true;
}

bool PriorityQueue::isEmpty() const { return head == nullptr; }

int PriorityQueue::size() const { return count; }

bool PriorityQueue::removeById(int id, Ticket& out) {
    Node* prev = nullptr;
    Node* cur = head;
    while (cur != nullptr && cur->data.ticketID != id) {
        prev = cur;
        cur = cur->next;
    }
    if (cur == nullptr) return false;

    if (prev == nullptr) head = cur->next;
    else prev->next = cur->next;

    out = cur->data;
    delete cur;
    --count;
    return true;
}

bool PriorityQueue::findById(int id, Ticket& out) const {
    for (Node* cur = head; cur != nullptr; cur = cur->next) {
        if (cur->data.ticketID == id) {
            out = cur->data;
            return true;
        }
    }
    return false;
}

int PriorityQueue::countWithPriority(int p) const {
    int n = 0;
    for (Node* cur = head; cur != nullptr; cur = cur->next) {
        if (cur->data.priority == p) ++n;
    }
    return n;
}

void PriorityQueue::forEach(void (*visit)(const Ticket&)) const {
    for (Node* cur = head; cur != nullptr; cur = cur->next) {
        visit(cur->data);
    }
}
