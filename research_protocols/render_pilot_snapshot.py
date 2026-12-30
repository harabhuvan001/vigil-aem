"""Render descriptive pilot results from independently verified aggregate JSON."""
import argparse,json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
ARMS=("B0","B1","B2","B3","B4","reject-all")
def render(data,folder):
    folder.mkdir(parents=True,exist_ok=True);n=data["n_families"]
    arms=data["arms"];labels=list(ARMS);s=[arms[a]["success"] for a in ARMS]
    help_=[arms[a]["HELP"] for a in ARMS];harm=[arms[a]["HARM"] for a in ARMS]
    fig,axs=plt.subplots(1,2,figsize=(7.2,3.1),layout="constrained")
    x=range(len(ARMS))
    axs[0].bar(x,s,color="#476c85");axs[0].set_ylim(0,n+1);axs[0].set_ylabel("Correct families (of "+str(n)+")");axs[0].set_xticks(list(x),labels,rotation=30,ha="right")
    for i,v in enumerate(s):axs[0].text(i,v+.16,str(v),ha="center",fontsize=8)
    for i,(h,d) in enumerate(zip(help_,harm,strict=True)):
        axs[1].bar(i-.18,h,.35,color="#358363",label="HELP" if i==0 else None)
        axs[1].bar(i+.18,d,.35,color="#b14e56",label="HARM" if i==0 else None)
    axs[1].set_xticks(list(x),labels,rotation=30,ha="right");axs[1].set_ylabel("Paired changes vs B0 (families)");axs[1].set_ylim(0,max([*help_,*harm,1])+1);axs[1].legend(frameon=False,fontsize=8)
    for ax in axs:
        ax.spines[['top','right']].set_visible(False);ax.grid(axis='y',alpha=.15);ax.set_axisbelow(True);ax.yaxis.set_major_locator(MaxNLocator(integer=True))
    fig.suptitle(f"Incomplete development pilot, {n} families; descriptive, not confirmatory",fontsize=10)
    fig.savefig(folder/"stage_b_partial.pdf",bbox_inches="tight");fig.savefig(folder/"stage_b_partial.png",dpi=200,bbox_inches="tight");plt.close(fig)
    lines=[r"\begin{tabular}{lrrrrrr}",r"\toprule",r"Arm & Correct & HELP & HARM & Exposed & Used & Cost \\",r"\midrule"]
    for a in ARMS:
        r=arms[a];lines.append(f"{a} & {r['success']}/{n} & {r['HELP']} & {r['HARM']} & {r['candidate_exposure']}/{n} & {r['memory_use']}/{n} & {r['tool_cost']} "+r"\\")
    lines.extend([r"\bottomrule",r"\end{tabular}"])
    (folder/"stage_b_partial.tex").write_text("\n".join(lines)+"\n")
    (folder/"STAGE_B_SCOPE.txt").write_text(f"{n} independent constructed development families; {data['n_calls']} real calls; {data['n_unique_prompts']} distinct prompts; {data['control_action_outcome_matches']} action/outcome matches with deterministic scripted control. Incomplete development pilot; no confirmation, no final holdout.\n")
def main():
    p=argparse.ArgumentParser();p.add_argument("aggregate",type=Path);p.add_argument("folder",type=Path);a=p.parse_args();d=json.loads(a.aggregate.read_text());assert d['n_calls']==6*d['n_families'];render(d,a.folder)
if __name__=="__main__":main()
