#include <iostream>
using namespace std;
int binarySearch(int a[], int n, int key) {
    int lo = 0, hi = n - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;
        cout << "lo=" << lo << " hi=" << hi << " mid=" << mid << " a[mid]=" << a[mid] << endl;
        if (a[mid] == key) return mid;
        if (a[mid] < key) lo = mid + 1; else hi = mid - 1;
    }
    return -1;
}
int main() {
    int a[] = {7, 17, 27, 37, 47, 57, 67, 77, 87, 97};
    int r = binarySearch(a, 10, 57);
    cout << "found at index " << r << endl;
}
