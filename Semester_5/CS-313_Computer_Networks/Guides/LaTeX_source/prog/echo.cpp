#include <arpa/inet.h>
#include <iostream>
#include <string>
#include <sys/socket.h>
#include <sys/wait.h>
#include <unistd.h>
using namespace std;

int main() {
    sockaddr_in a{};                              // address: this computer, port chosen by the system
    a.sin_family = AF_INET;
    a.sin_addr.s_addr = htonl(INADDR_LOOPBACK);   // 127.0.0.1
    int ls = socket(AF_INET, SOCK_STREAM, 0);     // SOCK_STREAM = TCP, SOCK_DGRAM = UDP
    if (bind(ls, (sockaddr*)&a, sizeof a) < 0 || listen(ls, 5) < 0) { perror("server"); return 1; }
    socklen_t len = sizeof a;
    getsockname(ls, (sockaddr*)&a, &len);         // read back the chosen port

    if (fork() == 0) {                            // child process = client
        int s = socket(AF_INET, SOCK_STREAM, 0);
        connect(s, (sockaddr*)&a, sizeof a);      // the three-way handshake happens here
        string msg = "hello server";
        write(s, msg.data(), msg.size());
        char buf[100]; int n = read(s, buf, sizeof buf);
        cout << "client got: " << string(buf, n) << endl;
        close(s); return 0;                       // close sends FIN
    }
    int c = accept(ls, nullptr, nullptr);         // parent process = server
    char buf[100]; int n = read(c, buf, sizeof buf);
    cout << "server got: " << string(buf, n) << endl;
    string reply = "echo " + string(buf, n);
    write(c, reply.data(), reply.size());
    close(c); wait(nullptr); close(ls);
}
