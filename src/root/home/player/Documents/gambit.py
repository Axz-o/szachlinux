"""Run with F5 in Editor or python3 Documents/gambit.py in Terminal."""
import platform
print("Hello from", platform.node(), "running Linux", platform.release())
print()
for rank in range(8, 0, -1):
    squares = ["##" if (rank + file) % 2 else "  " for file in range(8)]
    print(rank, "".join(squares))
print("  a b c d e f g h")
print("\nMake your next move.")
