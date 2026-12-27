#include <iostream>
#include <cstdlib>
using namespace std;
int main(int argc, char* argv[]) {               // argc = how many words, argv = the words
    int sum = 0;
    for (int i = 1; i < argc; i++) sum += atoi(argv[i]);
    cout << argc << " " << sum << endl;
}
