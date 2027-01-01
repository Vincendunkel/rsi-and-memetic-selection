"""Chapter 19. Independent paired validation at a fixed mixture of environments."""
import csv
import argparse
from pathlib import Path
import sys
import numpy as np

sys.dont_write_bytecode = True
from environment import contexts, choose
from stopping import ACTIONS, BUDGET, COST, PAIRS, emit, train

SEED = 19071
GROUPS = 32768
REVERSAL = .4666
POLICIES = ("inherit","reverse","pilot","reuse","reuse_fixed","discard_fixed")
CONTRASTS = ((2,0),(2,1),(3,0),(3,1),(3,2),(3,4),(4,5),(2,5),(1,0))


def block(i):
    rng = np.random.default_rng(np.random.SeedSequence([SEED,i]))
    pair = rng.integers(len(PAIRS))
    first_side = int(rng.integers(2))
    truth = pair*16+7
    stream = rng.random((2,BUDGET,8))
    pilot_u = rng.random((1,8))
    ranks = [rng.permutation(ACTIONS.shape[1]) for _ in range(2)]
    noise = rng.random((2,BUDGET)) < .10
    pilot_noise = rng.random() < .10
    first = contexts(stream[0],pair,first_side)
    n, _, labels = emit(truth,first,noise[0],first_side,False)
    teacher = train(first[:n],labels,ranks[0])
    out = np.empty((2,len(POLICIES),3))
    for changed in (0,1):
        side = first_side ^ changed
        ids = contexts(stream[1],pair,side)
        pilot = contexts(pilot_u,pair,side)
        chosen = choose(teacher,first_side,pilot)
        costs = np.cumsum(COST[:,ids,teacher],axis=1)
        y = ACTIONS[ids,teacher] ^ noise[1]
        py = ACTIONS[pilot,teacher] ^ pilot_noise
        fits = {}
        for j, name in enumerate(POLICIES):
            fixed = name in ("inherit","reverse")
            order = chosen if name in ("pilot","reuse") else first_side ^ int(name=="reverse")
            budget = BUDGET if fixed else BUDGET-2
            m = int(np.searchsorted(costs[order],budget,side="right"))
            reuse = name in ("reuse","reuse_fixed")
            if (m,reuse) not in fits:
                rows, labels = ids[:m], y[:m]
                if reuse:
                    rows = np.concatenate((pilot,rows))
                    labels = np.concatenate((py,labels))
                assert len(rows) == m+int(reuse)
                fits[m,reuse] = train(rows,labels,ranks[1])
            student = fits[m,reuse]
            out[changed,j] = (student==truth,m+int(reuse),
                              np.mean(ACTIONS[:,student]==ACTIONS[:,truth]))
    assert np.array_equal(out[:,3,1],out[:,2,1]+1)
    assert np.array_equal(out[:,4,1],out[:,5,1]+1)
    return out


def summary(data):
    mix = (1-REVERSAL)*data[:,0] + REVERSAL*data[:,1]
    yield ["scope","policy","reference","exact_or_difference","paired_se",
           "records_or_difference","accuracy_or_difference"]
    for scope, a in (("stable",data[:,0]),("reversed",data[:,1]),("mixture",mix)):
        for j,name in enumerate(POLICIES):
            means = a[:,j].mean(axis=0)
            yield [scope,name,"",means[0],"",means[1],means[2]]
        for left,right in CONTRASTS:
            d = a[:,left]-a[:,right]
            means = d.mean(axis=0)
            yield [scope,POLICIES[left],POLICIES[right],means[0],
                   d[:,0].std(ddof=1)/np.sqrt(len(d)),means[1],means[2]]
        np.testing.assert_allclose((a[:,3]-a[:,2])+(a[:,2]-a[:,5]),
                                   (a[:,3]-a[:,4])+(a[:,4]-a[:,5]),atol=1.e-12)


def plot(data):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(10,5.6))
    fig.subplots_adjust(left=.105, right=.95, bottom=.21, top=.77)
    fig.text(.065,.90,"When does reusing a diagnostic help?",fontsize=19,weight="bold",color="#183249")
    fig.text(.065,.835,"Exact rule recovery after two transfers across 32,768 synthetic populations",fontsize=11,color="#465e70")
    endpoints = data[:,:,:,0].mean(axis=0)
    d = endpoints[:,3:4]-endpoints[:,:2]
    lo,hi = d[0]/(d[0]-d[1])
    ax.axvspan(100*lo,100*hi,color="#dff3ed")
    for idx, label, color, style in [(0,"Inherit","#294b94","-"),(1,"Reverse","#bf5227","-"),
                                      (2,"Pilot only","#666d75","--"),(3,"Pilot and reuse","#007459","-")]:
        ax.plot([0,100],100*endpoints[:,idx],color=color,lw=2.6,ls=style,label=label)
    ax.text(50,21.45,"Reuse beats both fixed orders",ha="center",color="#005f4b",weight="bold")
    ax.set(xlim=(0,100),ylim=(12,23),xlabel="Probability of environmental reversal (%)",
           ylabel="Exact recovery (%)")
    ax.set_xticks([0,10,20,30,40,50,60,70,80,90,100])
    ax.set_yticks([12,14,16,18,20,22])
    ax.spines[["top","right","left"]].set_visible(False)
    ax.grid(axis="y",alpha=.22)
    fig.legend(*ax.get_legend_handles_labels(),loc="lower center",ncol=4,frameon=False,bbox_to_anchor=(.5,.025))
    fig.savefig(Path(__file__).with_name("validation.png"),dpi=155)
    print("Reuse crossing estimates",lo,hi,file=sys.stderr)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    parser.add_argument("--plot",action="store_true")
    args = parser.parse_args()
    data = np.stack([block(i) for i in range(GROUPS)])
    rows = [[x if isinstance(x,str) else f"{x:.9f}" for x in line]
            for line in summary(data)]
    for row in rows:
        print(",".join(row))
    if args.plot:
        plot(data)
    if args.write:
        with Path(__file__).with_name("validation_results.csv").open("w",newline="",encoding="utf8") as f:
            csv.writer(f,lineterminator="\n").writerows(rows)
