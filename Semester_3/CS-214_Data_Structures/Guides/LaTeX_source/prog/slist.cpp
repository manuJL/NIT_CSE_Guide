#include <iostream>
using namespace std;
struct Node { int data; Node* next; };
void insertFront(Node*& head, int x) { head = new Node{x, head}; }
void insertAfter(Node* p, int x)     { if (p) p->next = new Node{x, p->next}; }
void removeValue(Node*& head, int x) {
    Node *cur = head, *prev = nullptr;
    while (cur && cur->data != x) { prev = cur; cur = cur->next; }
    if (!cur) return;                       // not found
    if (!prev) head = cur->next;            // it was the first node
    else prev->next = cur->next;            // bypass it
    delete cur;
}
void reverse(Node*& head) {
    Node *prev = nullptr, *cur = head;
    while (cur) {
        Node* nxt = cur->next;              // 1. save the rest
        cur->next = prev;                   // 2. turn the arrow round
        prev = cur; cur = nxt;              // 3. move one step
    }
    head = prev;
}
int countGreater(Node* head, int k) {
    int c = 0;
    for (Node* p = head; p != nullptr; p = p->next) if (p->data > k) c++;
    return c;
}
void print(Node* p) { for (; p; p = p->next) cout << p->data << " -> "; cout << "NULL\n"; }
int main() {
    Node* head = nullptr;
    insertFront(head, 25); insertFront(head, 7); insertFront(head, 12);
    insertAfter(head, 40);        print(head);
    cout << "nodes greater than 10: " << countGreater(head, 10) << endl;
    removeValue(head, 7);         print(head);
    reverse(head);                print(head);
}
