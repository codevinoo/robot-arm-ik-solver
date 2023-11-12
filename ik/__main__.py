import argparse
import json
from ik.forward import fk_2link
from ik.inverse import ik_2link_analytical, ik_jacobian


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd")
    solve = sub.add_parser("solve")
    solve.add_argument("--x", type=float, required=True)
    solve.add_argument("--y", type=float, required=True)
    fk = sub.add_parser("fk")
    fk.add_argument("--joints", required=True)
    args = parser.parse_args()

    if args.cmd == "solve":
        t1, t2 = ik_2link_analytical(args.x, args.y)
        x, y = fk_2link(t1, t2)
        print(json.dumps({"joints": [t1, t2], "verified": [x, y]}, indent=2))
    elif args.cmd == "fk":
        t1, t2 = map(float, args.joints.split(","))
        x, y = fk_2link(t1, t2)
        print(json.dumps({"position": [x, y]}, indent=2))


if __name__ == "__main__":
    main()
