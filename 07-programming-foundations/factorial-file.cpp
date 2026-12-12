#include <fstream>
#include <iostream>
#include <string>

class Factorial {
public:
    unsigned long long calculate(int n) const
    {
        unsigned long long result = 1;
        for (int i = n; i > 1; --i) {
            result *= i;
        }
        return result;
    }
};

int main(int argc, char* argv[])
{
    if (argc != 2) {
        std::cerr << "Usage: factorial-file <input-file>\n";
        return 1;
    }

    std::ifstream source(argv[1]);
    std::string label;
    int n;
    double reading;
    if (!(source >> label >> n >> reading) || n < 0 || n > 20) {
        std::cerr << "Expected: label, integer from 0 to 20, and decimal reading.\n";
        return 1;
    }

    Factorial factorial;
    std::cout << label << ": " << n << "! = " << factorial.calculate(n)
              << ", reading = " << reading << "\n";
    return 0;
}
