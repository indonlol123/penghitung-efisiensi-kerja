"""CLI Python penghitung efisiensi kerja: output per jam dan persen terhadap target."""
import argparse
def efisiensi(output,jam,target_per_jam):
    per_jam=output/jam if jam else 0
    persen=per_jam/target_per_jam*100 if target_per_jam else 0
    return per_jam,persen
def main():
    p=argparse.ArgumentParser(description="Efisiensi kerja"); p.add_argument("output",type=float); p.add_argument("jam",type=float); p.add_argument("target",type=float); a=p.parse_args()
    pj,persen=efisiensi(a.output,a.jam,a.target); print(f"Output: {pj:.1f} per jam\nEfisiensi: {persen:.1f}% dari target")
if __name__=="__main__": main()
