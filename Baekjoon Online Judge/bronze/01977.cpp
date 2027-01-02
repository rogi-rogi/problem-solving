#include <iostream>


using namespace std;


int main()
{
    int M, N;
    cin >> M >> N;

    int sum = 0;
    int minimum = -1;

    for (int i = 1; i * i <= N; ++i) {
        int square = i * i;
        
        if (square < M)
            continue;
            
        if (minimum == -1)
            minimum = square;
            
        sum += square;
    }
    
    if (minimum == -1)
        cout << -1;
    else
        cout << sum << '\n' << minimum;
        
    return 0;
}
