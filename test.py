import sys

print(f"Dit programma heeft {len(sys.argv)} command-line argumenten.")
print(f"De naam van het bestand is {sys.argv[0]}")
print(len(sys.argv))
if len(sys.argv) > 1:
    print("De overige argumenten zijn:")
    for i in range(1, len(sys.argv)):
        print(sys.argv[i])
