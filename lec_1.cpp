#include <iostream>
using namespace std;

int main() {
    char ch;
    cout << "Provide your character: " << endl;
    cin >> ch;
    // ch == 'A'

    if (ch >= '0' && ch <= '9') {
        cout << "Numeric" << endl;
    } 
    else if (ch >= 'A' && ch <= 'Z') {
        cout << "Uppercase" << endl;
    }
    else if (ch >= 'a' && ch <= 'z') {
        cout << "Lowercase" << endl;
    }
    else {
        cout << "Special character" << endl;
    }

    return 0;
}