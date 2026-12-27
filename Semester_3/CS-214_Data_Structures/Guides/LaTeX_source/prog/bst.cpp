#include <iostream>
using namespace std;
struct Node { int key; Node *left = nullptr, *right = nullptr; Node(int k) : key(k) {} };
Node* insert(Node* t, int k) {
    if (!t) return new Node(k);
    if (k < t->key) t->left = insert(t->left, k);
    else if (k > t->key) t->right = insert(t->right, k);
    return t;
}
Node* removeKey(Node* t, int k) {
    if (!t) return nullptr;
    if (k < t->key) t->left = removeKey(t->left, k);
    else if (k > t->key) t->right = removeKey(t->right, k);
    else {
        if (!t->left)  { Node* r = t->right; delete t; return r; }   // 0 or 1 child
        if (!t->right) { Node* l = t->left;  delete t; return l; }
        Node* s = t->right;                       // 2 children: smallest key on the right
        while (s->left) s = s->left;
        t->key = s->key;                          // copy it up ...
        t->right = removeKey(t->right, s->key);   // ... and remove it from below
    }
    return t;
}
void inorder(Node* t)   { if (t) { inorder(t->left); cout << t->key << " "; inorder(t->right); } }
void preorder(Node* t)  { if (t) { cout << t->key << " "; preorder(t->left); preorder(t->right); } }
void postorder(Node* t) { if (t) { postorder(t->left); postorder(t->right); cout << t->key << " "; } }
int main() {
    Node* root = nullptr;
    for (int k : {50, 33, 44, 22, 77, 35, 60, 40}) root = insert(root, k);
    cout << "in:   "; inorder(root);   cout << "\npre:  "; preorder(root);
    cout << "\npost: "; postorder(root);
    root = removeKey(root, 33);
    cout << "\npre after deleting 33: "; preorder(root); cout << endl;
}
