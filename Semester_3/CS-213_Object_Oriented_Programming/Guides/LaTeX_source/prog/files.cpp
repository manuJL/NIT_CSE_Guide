#include <iostream>
#include <fstream>
#include <cstring>
using namespace std;
struct Item { int code; char name[20]; float cost; };
const char* F = "stock.dat";
void add(int c, const char* n, float p) {
    Item x{}; x.code = c; strncpy(x.name, n, 19); x.cost = p;
    ofstream f(F, ios::binary | ios::app);                       // app: write at the end
    f.write((char*)&x, sizeof x);
}
void modify(int c, float newCost) {
    fstream f(F, ios::binary | ios::in | ios::out); Item x;
    while (f.read((char*)&x, sizeof x))
        if (x.code == c) {
            x.cost = newCost;
            f.seekp(-(int)sizeof x, ios::cur);                   // go back one record
            f.write((char*)&x, sizeof x); return;
        }
    cout << "item " << c << " not found\n";
}
void display() {
    ifstream f(F, ios::binary); Item x;
    while (f.read((char*)&x, sizeof x)) cout << x.code << "  " << x.name << "  " << x.cost << endl;
}
int main() {
    remove(F);
    add(1, "pen", 10); add(2, "book", 45); add(3, "bag", 700);
    modify(2, 50); modify(9, 1);
    display();
    ifstream f(F, ios::binary); f.seekg(0, ios::end);            // jump to the end
    cout << f.tellg() / sizeof(Item) << " records\n";
    f.seekg(2 * sizeof(Item)); Item x; f.read((char*)&x, sizeof x);
    cout << "third record: " << x.name << endl;
}
