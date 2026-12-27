#include <iostream>
#include <vector>
using namespace std;
class Shape {                                    // abstract class
public:
    virtual double area() const = 0;             // pure virtual function
    virtual ~Shape() {}
};
class Circle : public Shape {
    double r;
public:
    Circle(double x) : r(x) {}
    double area() const override { return 3.14159 * r * r; }
};
class Rectangle : public Shape {
    double a, b;
public:
    Rectangle(double x, double y) : a(x), b(y) {}
    double area() const override { return a * b; }
};
int main() {
    vector<Shape*> s = { new Circle(2), new Rectangle(3, 4) };
    for (Shape* p : s) cout << p->area() << endl;     // decided while the program runs
    for (Shape* p : s) delete p;
    // Shape x;                                   // error: Shape is abstract
}
