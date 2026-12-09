if __name__ == '__main__':
    N = int(input())

    print("? 1", flush=True)
    first = int(input())
    
    print(f"? {N}", flush=True)
    last = int(input())
    
    print(f"! {last - first}", flush=True)
