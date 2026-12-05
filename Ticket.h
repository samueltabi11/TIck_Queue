#ifndef TICKET_H
#define TICKET_H

#include <string>

// Urgency levels: 1 = most urgent, 4 = least urgent.
const int PRIORITY_MIN = 1;
const int PRIORITY_MAX = 4;

struct Ticket {
    int ticketID;             // unique, assigned automatically (starts at 1001)
    std::string customerName; // who reported the issue
    std::string description;  // short description of the problem
    int priority;             // 1 (Critical) .. 4 (Low)
    int arrivalOrder;         // tie-breaker: lower = arrived earlier

    Ticket() : ticketID(0), priority(PRIORITY_MAX), arrivalOrder(0) {}
    Ticket(int id, const std::string& name, const std::string& desc,
           int prio, int order)
        : ticketID(id), customerName(name), description(desc),
          priority(prio), arrivalOrder(order) {}
};

// Human-readable label for a priority level.
inline std::string priorityLabel(int p) {
    switch (p) {
        case 1: return "1-Critical";
        case 2: return "2-High";
        case 3: return "3-Medium";
        case 4: return "4-Low";
        default: return "?-Unknown";
    }
}

#endif
