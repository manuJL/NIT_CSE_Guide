#include <iostream>
#include <string>
using namespace std;

// remainder of the modulo-2 division  bits / gen
string divide(string bits, const string& gen) {
    int n = bits.size(), g = gen.size();
    for (int i = 0; i + g <= n; i++)
        if (bits[i] == '1')                      // "it goes in": XOR
            for (int j = 0; j < g; j++)
                bits[i + j] = (bits[i + j] == gen[j]) ? '0' : '1';
    return bits.substr(n - g + 1);
}
void send(string data, string gen) {
    string crc  = divide(data + string(gen.size() - 1, '0'), gen);
    string word = data + crc;
    cout << data << " / " << gen << "  CRC " << crc << "  codeword " << word
         << "  receiver gets " << divide(word, gen);
    word[2] = (word[2] == '1') ? '0' : '1';      // damage the third bit
    cout << "  with an error " << divide(word, gen) << "\n";
}
int main() {
    send("1001", "1011");          // EC-421, May 2023
    send("1011001", "1011");       // ECD-423, May 2022
    send("1010011010", "10111");   // ECD-423, May 2018
    send("11001001", "1001");      // NIT Kurukshetra, May 2022
}
