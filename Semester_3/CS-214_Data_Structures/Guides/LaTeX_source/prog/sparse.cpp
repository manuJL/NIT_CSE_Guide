#include <iostream>
using namespace std;
struct Term { int row, col, val; };
int main() {
    // A[0] holds: rows, columns, number of non-zero terms
    Term A[] = {{5,8,9},{0,1,9},{0,5,4},{1,2,6},{1,6,1},{2,3,5},{2,6,1},{3,6,3},{4,2,6}};
    A[0].val = 8;
    int terms = A[0].val, cols = A[0].col;
    Term B[9]; B[0] = {cols, A[0].row, terms};
    int count[8] = {0}, start[8];
    for (int i = 1; i <= terms; i++) count[A[i].col]++;       // terms in each column
    start[0] = 1;
    for (int c = 1; c < cols; c++) start[c] = start[c-1] + count[c-1];
    for (int i = 1; i <= terms; i++) {                        // put each term straight in place
        int p = start[A[i].col]++;
        B[p] = {A[i].col, A[i].row, A[i].val};
    }
    for (int i = 0; i <= terms; i++) cout << B[i].row << " " << B[i].col << " " << B[i].val << endl;
}
