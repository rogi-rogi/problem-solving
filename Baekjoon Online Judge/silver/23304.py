if __name__ == "__main__":
    S = input()
    
    while len(S) > 1:
        if S != S[::-1]:
            print("IPSELENTI")
            break
        S = S[:len(S) // 2]
    else:
        print("AKARAKA")
