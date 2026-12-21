def zecimal_la_virgula_fixa(numar, biti_intreg, biti_fract):
    semn = '1' if numar < 0 else '0'
    val = abs(numar)

    parte_intreaga = int(val)
    parte_fract = val - parte_intreaga

    # Convertim partea întreagă în binar
    bin_intreg = bin(parte_intreaga)[2:]
    if len(bin_intreg) > biti_intreg:
        return None, f"Eroare: Partea intreaga ({parte_intreaga}) nu incape in {biti_intreg} biti."
    bin_intreg = bin_intreg.zfill(biti_intreg)

    # Convertim partea fracționară în binar
    bin_fract = ""
    f = parte_fract
    for _ in range(biti_fract):
        f *= 2
        bit = int(f)
        bin_fract += str(bit)
        f -= bit

    return f"{semn} | {bin_intreg}.{bin_fract}", None


def main():
    try:
        numar = float(input("Introdu numarul zecimal (ex: 5.75 sau -3.25): ").strip())
        biti_intreg = int(input("Numar de biti pentru partea intreaga (ex: 4): ").strip())
        biti_fract = int(input("Numar de biti pentru partea fractionara (ex: 4): ").strip())
    except ValueError:
        print("Eroare: Te rog introdu valori numerice valide.")
        return

    if biti_intreg <= 0 or biti_fract < 0:
        print("Eroare: Numarul de biti trebuie sa fie pozitiv.")
        return

    rezultat, eroare = zecimal_la_virgula_fixa(numar, biti_intreg, biti_fract)
    if eroare:
        print(eroare)
    else:
        print(f"Reprezentare in virgula fixa (semn | intreg.fract): {rezultat}")


if __name__ == "__main__":
    main()
