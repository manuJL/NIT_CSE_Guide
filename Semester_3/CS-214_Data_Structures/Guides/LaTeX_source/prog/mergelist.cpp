#include <iostream>
using namespace std;
struct Node { int data; Node* next; };
Node* merge(Node* a, Node* b) {
    Node dummy{0, nullptr};              // a header on the stack makes the start simple
    Node* tail = &dummy;                 // last node of the result
    while (a && b) {
        if (a->data <= b->data) { tail->next = a; a = a->next; }
        else                    { tail->next = b; b = b->next; }
        tail = tail->next;
    }
    tail->next = a ? a : b;              // join what is left
    return dummy.next;
}
int main() {
    Node a3{15, nullptr}, a2{8, &a3}, a1{2, &a2};
    Node b3{20, nullptr}, b2{8, &b3}, b1{5, &b2};
    for (Node* p = merge(&a1, &b1); p; p = p->next) cout << p->data << " ";
    cout << endl;
}
