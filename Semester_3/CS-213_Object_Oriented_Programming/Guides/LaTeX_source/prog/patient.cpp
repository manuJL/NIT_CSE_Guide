#include <iostream>
#include <string>
#include <vector>
using namespace std;
class Person {                                         // first base class
protected: string name; char sex; int age;
public:
    void read()       { cin >> name >> sex >> age; }
    void show() const { cout << name << " " << sex << " " << age; }
};
class Illness {                                        // second base class
protected: int ward, bed; string nature;
public:
    void read()       { cin >> ward >> bed >> nature; }
    void show() const { cout << " ward " << ward << " bed " << bed << " " << nature; }
};
class Patient : public Person, public Illness {        // multiple inheritance
    string admitted;
public:
    void read()       { Person::read(); Illness::read(); cin >> admitted; }     // both bases have read()
    void show() const { Person::show(); Illness::show(); cout << " admitted " << admitted << endl; }
};
int main() {
    vector<Patient> db; int choice;
    while (cin >> choice && choice != 3) {             // 1 add, 2 list, 3 end
        if (choice == 1) { Patient p; p.read(); db.push_back(p); }
        if (choice == 2) for (const Patient& p : db) p.show();
    }
}
