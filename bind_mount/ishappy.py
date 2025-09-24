def isHappy(n: int) -> bool:
    """
    Returns True if n is a happy number, False otherwise.
    """
    x = set()
    while n != 1:
        if n in x:
            return False
        x.add(n)
        n = sum(int(y) ** 2 for y in str(n))
    return True


if __name__ == "__main__":
    sample0_output = isHappy(19)
    sample1_output = isHappy(2)

    with open("/app/bind_mount/output.txt", "w") as f:
        f.write(f"19: {sample0_output}\n")
        f.write(f"2: {sample1_output}\n")

    print("Results saved to /app/bind_mount/output.txt")