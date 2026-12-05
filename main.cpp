#include <iostream>
#include <iomanip>
#include <string>
#include <sstream>
#include "Ticket.h"
#include "PriorityQueue.h"

using namespace std;

// ---------- Input helpers (robust against bad input and EOF) ----------

// Reads a full line. Returns false if input has ended (EOF).
static bool readLine(const string& prompt, string& line) {
    cout << prompt;
    return static_cast<bool>(getline(cin, line));
}

static string trim(const string& s) {
    size_t a = s.find_first_not_of(" \t\r\n");
    if (a == string::npos) return "";
    size_t b = s.find_last_not_of(" \t\r\n");
    return s.substr(a, b - a + 1);
}

// Parses a whole string as an int; rejects "12abc", "", "abc".
static bool parseInt(const string& s, int& value) {
    string t = trim(s);
    if (t.empty()) return false;
    istringstream iss(t);
    int v;
    char extra;
    if (!(iss >> v) || (iss >> extra)) return false;
    value = v;
    return true;
}

// Keeps asking until the user enters an integer in [lo, hi].
// Returns false only if input ends.
static bool readIntInRange(const string& prompt, int lo, int hi, int& value) {
    string line;
    while (true) {
        if (!readLine(prompt, line)) return false;
        int v;
        if (parseInt(line, v) && v >= lo && v <= hi) {
            value = v;
            return true;
        }
        cout << "  Invalid input. Please enter a number from " << lo
             << " to " << hi << ".\n";
    }
}

// Keeps asking until the user types a non-empty line.
static bool readNonEmpty(const string& prompt, string& value) {
    string line;
    while (true) {
        if (!readLine(prompt, line)) return false;
        line = trim(line);
        if (!line.empty()) {
            value = line;
            return true;
        }
        cout << "  This field cannot be empty.\n";
    }
}

// ---------- Display helpers ----------

static void printHeader() {
    cout << left << setw(6) << "ID" << setw(12) << "Priority"
         << setw(14) << "Customer" << "Description\n";
}

static void printTicketRow(const Ticket& t) {
    cout << left << setw(6) << t.ticketID
         << setw(12) << priorityLabel(t.priority)
         << setw(14) << t.customerName
         << t.description << "\n";
}

static void printMenu() {
    cout << "\n===== CUSTOMER SUPPORT TICKET SYSTEM =====\n"
         << "1. Add ticket\n"
         << "2. Resolve next ticket\n"
         << "3. Escalate ticket\n"
         << "4. View next ticket\n"
         << "5. View all tickets\n"
         << "6. Search by ID\n"
         << "7. Statistics\n"
         << "0. Exit\n";
}

// ---------- Program state ----------

struct Counters {
    int nextID = 1001;       // next ticket ID to assign
    int nextArrival = 1;     // next arrival-order number
    int totalCreated = 0;
    int resolved = 0;
};

// ---------- Menu actions ----------

static bool addTicket(PriorityQueue& pq, Counters& c) {
    string name, desc;
    int prio;
    if (!readNonEmpty("Customer name: ", name)) return false;
    if (!readNonEmpty("Problem description: ", desc)) return false;
    cout << "Urgency levels: 1=Critical 2=High 3=Medium 4=Low\n";
    if (!readIntInRange("Urgency (1-4): ", PRIORITY_MIN, PRIORITY_MAX, prio))
        return false;

    Ticket t(c.nextID++, name, desc, prio, c.nextArrival++);
    pq.enqueue(t);
    ++c.totalCreated;
    cout << "Ticket #" << t.ticketID << " added (" << priorityLabel(prio)
         << ").\n";
    return true;
}

static void resolveNext(PriorityQueue& pq, Counters& c) {
    Ticket t;
    if (!pq.dequeue(t)) {
        cout << "No tickets are waiting.\n";
        return;
    }
    ++c.resolved;
    cout << "Resolving ticket:\n";
    printHeader();
    printTicketRow(t);
}

static bool escalateTicket(PriorityQueue& pq) {
    if (pq.isEmpty()) {
        cout << "No tickets are waiting.\n";
        return true;
    }
    int id;
    if (!readIntInRange("Ticket ID to escalate: ", 1, 2147483647, id))
        return false;

    Ticket t;
    if (!pq.findById(id, t)) {
        cout << "Ticket #" << id << " not found.\n";
        return true;
    }
    if (t.priority == PRIORITY_MIN) {
        cout << "Ticket #" << id << " is already Critical.\n";
        return true;
    }

    cout << "Ticket #" << id << " is currently " << priorityLabel(t.priority)
         << ".\n";
    cout << "Enter new level (1-" << (t.priority - 1)
         << ") or press Enter to raise by one level: ";
    string line;
    if (!getline(cin, line)) return false;

    int newPrio = t.priority - 1;
    if (!trim(line).empty()) {
        int v;
        if (!parseInt(line, v) || v < PRIORITY_MIN || v >= t.priority) {
            cout << "Invalid level. Ticket unchanged.\n";
            return true;
        }
        newPrio = v;
    }

    // Remove and re-insert so the ticket moves to its new position.
    // arrivalOrder is kept, so it is placed fairly among its new level.
    Ticket removed;
    pq.removeById(id, removed);
    removed.priority = newPrio;
    pq.enqueue(removed);
    cout << "Ticket #" << id << " escalated to " << priorityLabel(newPrio)
         << ".\n";
    return true;
}

static void viewNext(const PriorityQueue& pq) {
    Ticket t;
    if (!pq.peek(t)) {
        cout << "No tickets are waiting.\n";
        return;
    }
    cout << "Next ticket to be handled:\n";
    printHeader();
    printTicketRow(t);
}

static void viewAll(const PriorityQueue& pq) {
    if (pq.isEmpty()) {
        cout << "No tickets are waiting.\n";
        return;
    }
    cout << "\n";
    printHeader();
    pq.forEach(printTicketRow);
}

static bool searchById(const PriorityQueue& pq) {
    int id;
    if (!readIntInRange("Ticket ID to search: ", 1, 2147483647, id))
        return false;
    Ticket t;
    if (pq.findById(id, t)) {
        printHeader();
        printTicketRow(t);
    } else {
        cout << "Ticket #" << id << " not found among waiting tickets.\n";
    }
    return true;
}

static void showStatistics(const PriorityQueue& pq, const Counters& c) {
    cout << "\n--- Statistics ---\n"
         << "Total tickets created : " << c.totalCreated << "\n"
         << "Waiting               : " << pq.size() << "\n"
         << "Resolved              : " << c.resolved << "\n"
         << "Waiting by urgency:\n";
    for (int p = PRIORITY_MIN; p <= PRIORITY_MAX; ++p) {
        cout << "  " << left << setw(12) << priorityLabel(p) << ": "
             << pq.countWithPriority(p) << "\n";
    }
}

// ---------- Main loop ----------

int main() {
    PriorityQueue pq;
    Counters counters;
    bool running = true;

    while (running) {
        printMenu();
        int choice;
        if (!readIntInRange("Enter choice: ", 0, 7, choice)) break; // EOF

        bool ok = true;
        switch (choice) {
            case 1: ok = addTicket(pq, counters); break;
            case 2: resolveNext(pq, counters); break;
            case 3: ok = escalateTicket(pq); break;
            case 4: viewNext(pq); break;
            case 5: viewAll(pq); break;
            case 6: ok = searchById(pq); break;
            case 7: showStatistics(pq, counters); break;
            case 0: running = false; break;
        }
        if (!ok) break; // input stream ended mid-prompt
    }

    cout << "Goodbye. Freeing memory and exiting.\n";
    return 0; // PriorityQueue destructor frees every node
}
