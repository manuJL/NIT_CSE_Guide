#include <iostream>
using namespace std;
class Student {
    int roll; static int count;                  // one copy for the whole class
public:
    Student() { roll = ++count; }                // roll numbers are given automatically
    static int howMany() { return count; }       // may use only static members
    void show() const { cout << "roll " << roll << endl; }
};
int Student::count = 0;                          // define it once, outside the class
int main() {
    Student s[3];                                // array of objects
    s[2].show();
    cout << Student::howMany() << endl;
}
