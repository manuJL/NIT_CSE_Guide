#include <iostream>
#include <string>
using namespace std;
class CellUser {                                   // base class
protected:
    string name; int freePulses, used;
public:
    CellUser(string n, int f, int u) : name(n), freePulses(f), used(u) {}
    virtual int timeLeft() const { return used < freePulses ? freePulses - used : 0; }
    virtual void bill() const = 0;                 // every kind prints its own bill
    virtual ~CellUser() {}
};
class PostPaid : public CellUser {
public:
    PostPaid(string n, int f, int u) : CellUser(n, f, u) {}
    void bill() const override {
        int extra = used > freePulses ? used - freePulses : 0;
        cout << name << ": extra pulses " << extra << ", bill Rs " << extra * 1.90 << endl;
    }
};
class PrePaid : public CellUser {
public:
    PrePaid(string n, int f, int u) : CellUser(n, f, u) {}
    void bill() const override { cout << name << ": prepaid, pulses left " << timeLeft() << endl; }
};
int main() {
    PostPaid a("Asha", 100, 250); PrePaid b("Ravi", 200, 120);
    CellUser* u[] = { &a, &b };
    for (CellUser* p : u) p->bill();
}
