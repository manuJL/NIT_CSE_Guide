#include <iostream>
using namespace std;
struct Term { int coef, exp; Term* next; };
void append(Term*& head, Term*& tail, int c, int e) {
    if (c == 0) return;                           // zero terms are not stored
    Term* t = new Term{c, e, nullptr};
    if (!head) head = tail = t; else { tail->next = t; tail = t; }
}
Term* add(Term* a, Term* b) {                     // both lists in falling powers
    Term *h = nullptr, *t = nullptr;
    while (a && b) {
        if (a->exp > b->exp)      { append(h, t, a->coef, a->exp); a = a->next; }
        else if (a->exp < b->exp) { append(h, t, b->coef, b->exp); b = b->next; }
        else { append(h, t, a->coef + b->coef, a->exp); a = a->next; b = b->next; }
    }
    for (; a; a = a->next) append(h, t, a->coef, a->exp);
    for (; b; b = b->next) append(h, t, b->coef, b->exp);
    return h;
}
void print(Term* p) { for (; p; p = p->next) cout << "[" << p->coef << "|" << p->exp << "] "; cout << endl; }
int main() {
    Term *a = nullptr, *at = nullptr, *b = nullptr, *bt = nullptr;
    append(a, at, 5, 2); append(a, at, 4, 1); append(a, at, 2, 0);   // 5x^2 + 4x + 2
    append(b, bt, -5, 1); append(b, bt, -5, 0);                      // -5x - 5
    print(add(a, b));                                                // 5x^2 - x - 3
}
