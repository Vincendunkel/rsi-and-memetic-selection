"""Chapter 26. Cross old and revised editors with old and revised targets."""
import argparse
import csv
import sys
from pathlib import Path
import numpy as np

sys.dont_write_bytecode = True
from editors import MAPS, SETS, TOTAL, lookup


def generate():
    ability,menu,best,meta = lookup()
    maps = np.arange(len(MAPS))[:,None]
    s = np.broadcast_to(np.arange(len(SETS)),menu.shape)
    t = best[menu,s]
    old = menu
    new = menu[maps,t]
    old_on_old = ability[t]-ability[s]
    old_on_new = ability[best[old,t]]-ability[t]
    new_on_old = ability[best[new,s]]-ability[s]
    new_on_new = ability[best[new,t]]-ability[t]
    effect = new_on_new-old_on_new
    on_old = new_on_old-old_on_old
    external = meta[new]-meta[old]
    assert (new_on_new>=0).all() and (old_on_new>=0).all()
    assert (effect[t==s]==0).all()
    # Independent formula for the value of the exchanged menu labels.
    for m,i in zip(*np.nonzero(t!=s)):
        f = t[m,i]
        old_choices = set(SETS[old[m,i]])
        new_choices = set(SETS[new[m,i]])
        removed, = old_choices-new_choices
        added, = new_choices-old_choices
        for target, delta in [(f,effect[m,i]),(i,on_old[m,i])]:
            present = SETS[target]
            def gain(j):
                return 0 if j in present else max(0,max(present)-j)
            common = max(map(gain, old_choices & new_choices))
            assert delta==max(0,gain(added)-common)-max(0,gain(removed)-common)
    # Compare every revised editor on targets disjoint from both source identities.
    disjoint = (external-effect-on_old)/(len(SETS)-2)
    assert np.array_equal(external[t==s],np.zeros_like(external[t==s]))
    panel = np.zeros_like(effect)
    for f in range(len(SETS)):
        panel += (ability[best[new,f]]-ability[best[old,f]])*((s!=f)&(t!=f))
    assert np.array_equal(panel,external-effect-on_old)
    yield ["scope","cases","old_on_old","old_on_new","new_on_old","new_on_new",
           "effect_revised_target","effect_original_target","interaction","common_panel_effect","disjoint_effect",
           "helped","tied","hurt","new_positive","old_positive","only_new_positive","only_old_positive"]
    for name,mask in [
            ("all",s>=0), ("accepted",s!=t), ("positive_second_gain",new_on_new>0),
            ("helps_revised",effect>0), ("hurts_revised",effect<0),
            ("helps_external",external>0), ("hurts_external",external<0),
            ("revised_only",(new_on_new>0)&(old_on_new==0)),
            ("original_only",(old_on_new>0)&(new_on_new==0))]:
        measures = [old_on_old,old_on_new,new_on_old,new_on_new,
                    effect,on_old,effect-on_old,external/len(SETS),disjoint]
        events = [effect>0,effect==0,effect<0,new_on_new>0,old_on_new>0,
                  (new_on_new>0)&(old_on_new==0),(old_on_new>0)&(new_on_new==0)]
        yield [name,int(mask.sum()),*[f"{x[mask].mean()/TOTAL:.9f}" for x in measures],
               *[int((event&mask).sum()) for event in events]]
    for name,mask in [("new_only",(new_on_new>0)&(old_on_new==0)&(external<0)),
                      ("old_only",(old_on_new>0)&(new_on_new==0)&(external>0))]:
        m,i = np.argwhere(mask)[0]
        j = t[m,i]
        print(name,MAPS[m],SETS[i],SETS[j],SETS[best[old[m,i],j]],
              SETS[best[new[m,i],j]],external[m,i],file=sys.stderr)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args = parser.parse_args()
    rows = list(generate())
    for row in rows:
        print(",".join(map(str,row)))
    if args.write:
        with Path(__file__).with_name("counterfactual_results.csv").open("w",newline="",encoding="utf8") as f:
            csv.writer(f,lineterminator="\n").writerows(rows)
