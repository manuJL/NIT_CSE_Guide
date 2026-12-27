#include <iostream>
using namespace std;
inline int square(int x) { return x * x; }
void swapPtr(int* a, int* b) { int t = *a; *a = *b; *b = t; }
void swapRef(int& a, int& b) { int t = a; a = b; b = t; }
int main() {
    int n = 5; int* p = &n; int** pp = &p;       // pointer to a pointer
    **pp = 8;
    cout << n << " " << *p << " " << (*pp == &n) << endl;
    int a[4] = {10, 20, 30, 40}; int* q = a;
    cout << *(q + 2) << " " << a[2] << " " << *q + 2 << endl;
    int x = 1, y = 2;
    swapPtr(&x, &y); cout << x << " " << y << endl;
    swapRef(x, y);   cout << x << " " << y << endl;
    cout << square(7) << endl;
}
