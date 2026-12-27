#include <iostream>
using namespace std;
const int N = 5;                 // holds N-1 = 4 items, one cell is kept empty
int q[N], front = 0, rear = 0;   // front: first item, rear: next free cell
bool isEmpty() { return front == rear; }
bool isFull()  { return (rear + 1) % N == front; }
void enqueue(int x) {
    if (isFull()) { cout << "overflow on " << x << endl; return; }
    q[rear] = x; rear = (rear + 1) % N;
}
int dequeue() {
    if (isEmpty()) { cout << "underflow" << endl; return -1; }
    int x = q[front]; front = (front + 1) % N; return x;
}
int main() {
    for (int x : {10, 20, 30, 40, 50}) enqueue(x);
    cout << "removed " << dequeue() << " and " << dequeue() << endl;
    enqueue(60);                 // goes into the empty cell, then rear wraps round
    cout << "front=" << front << " rear=" << rear
         << " count=" << (rear - front + N) % N << endl;
}
