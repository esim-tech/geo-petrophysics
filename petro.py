"""Petrophysics basics: density porosity and Archie water saturation."""
import argparse


def density_porosity(rho_bulk, rho_matrix=2.65, rho_fluid=1.0):
    """Porosity from bulk density (g/cc). Defaults: sandstone matrix, water."""
    return (rho_matrix - rho_bulk) / (rho_matrix - rho_fluid)


def archie_sw(rt, rw, phi, a=1.0, m=2.0, n=2.0):
    """Water saturation from Archie's equation."""
    return ((a * rw) / (phi ** m * rt)) ** (1 / n)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--rhob", type=float, required=True, help="bulk density (g/cc)")
    p.add_argument("--rt", type=float, required=True, help="true resistivity (ohm-m)")
    p.add_argument("--rw", type=float, required=True, help="formation water resistivity (ohm-m)")
    args = p.parse_args()

    phi = density_porosity(args.rhob)
    if not 0 < phi <= 1:
        raise SystemExit("Porosity out of range - check your inputs.")
    sw = min(archie_sw(args.rt, args.rw, phi), 1.0)

    print(f"Porosity: {phi:.1%}")
    print(f"Water saturation: {sw:.1%}")
    print(f"Hydrocarbon saturation: {1 - sw:.1%}")


if __name__ == "__main__":
    main()
