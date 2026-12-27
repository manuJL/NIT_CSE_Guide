#include <iostream>
using namespace std;
class Distance {
    int feet; float inches;
public:
    Distance(int f = 0, float i = 0) : feet(f), inches(i) {}
    Distance operator+(const Distance& d) const {
        int f = feet + d.feet; float i = inches + d.inches;
        while (i >= 12) { i -= 12; f++; }        // 12 inches make one foot
        return Distance(f, i);
    }
    void show() const { cout << feet << " feet " << inches << " inches" << endl; }
};
int main() {
    Distance a(5, 8), b(6, 7.5);
    Distance c = a + b;                          // means a.operator+(b)
    c.show();
}
