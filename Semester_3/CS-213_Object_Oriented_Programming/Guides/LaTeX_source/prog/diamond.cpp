#include <iostream>
using namespace std;
class Student              { public: int roll; Student(int r = 0) : roll(r) { cout << "Student "; } };
class Test  : virtual public Student { public: int marks = 80; Test()  { cout << "Test "; } };
class Sport : virtual public Student { public: int score = 7;  Sport() { cout << "Sport "; } };
class Result : public Test, public Sport {
public:
    Result(int r) : Student(r) { cout << "Result" << endl; }
    void show() { cout << "roll " << roll << " total " << marks + score << endl; }   // roll: no ambiguity
};
int main() { Result r(12); r.show(); }
