#include <iostream>
#include <algorithm>
using namespace std;
struct Node { int key; Node *left, *right; };
int height(Node* t)   { return t ? 1 + max(height(t->left), height(t->right)) : -1; }
int external(Node* t) {                    // nodes with no child (leaves)
    if (!t) return 0;
    if (!t->left && !t->right) return 1;
    return external(t->left) + external(t->right);
}
int internalN(Node* t) {                   // nodes with at least one child
    if (!t || (!t->left && !t->right)) return 0;
    return 1 + internalN(t->left) + internalN(t->right);
}
int main() {
    Node d{4,0,0}, e{5,0,0}, c{3,0,0}, b{2,&d,&e}, a{1,&b,&c};
    cout << "height " << height(&a) << ", external " << external(&a)
         << ", internal " << internalN(&a) << endl;
}
