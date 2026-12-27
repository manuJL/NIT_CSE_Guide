#include <iostream>
using namespace std;
struct Node { int data; Node *prev, *next; };
Node* head = nullptr;                      // circular: last->next == head
void insertEnd(int x) {
    Node* t = new Node{x, nullptr, nullptr};
    if (!head) { t->next = t->prev = t; head = t; return; }
    Node* last = head->prev;
    t->next = head;  t->prev = last;       // first set the two links of the new node
    last->next = t;  head->prev = t;       // then the two links that point to it
}
void removeValue(int x) {
    if (!head) return;
    Node* p = head;
    do {
        if (p->data == x) {
            if (p->next == p) head = nullptr;          // only node
            else {
                p->prev->next = p->next;
                p->next->prev = p->prev;
                if (p == head) head = p->next;
            }
            delete p; return;
        }
        p = p->next;
    } while (p != head);
}
void print() {
    if (!head) { cout << "empty\n"; return; }
    Node* p = head;
    do { cout << p->data << " <-> "; p = p->next; } while (p != head);
    cout << "(back to " << head->data << ")\n";
}
int main() {
    for (int x : {10, 20, 30, 40}) insertEnd(x);
    print();
    removeValue(10); removeValue(30);
    print();
}
