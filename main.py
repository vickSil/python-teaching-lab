from pathlib import Path
import json
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from src.exercises import media,frequencias,resumo_turma
def main():
    out=Path('outputs');out.mkdir(exist_ok=True)
    df=pd.DataFrame({'turma':['A','A','B','B','B'],'nota':[7,9,8,6,10]})
    r=resumo_turma(df);r.to_csv(out/'resumo.csv')
    r['mean'].plot.bar(color='#176B74',ylim=(0,10),title='Média por turma fictícia')
    plt.ylabel('Nota');plt.tight_layout();plt.savefig(out/'medias.png',dpi=140);plt.close()
    m={'lessons':4,'planned_hours':8,'sample_media':media([7,9,8]),'topics':frequencias(['Python','SQL','Python'])}
    (out/'metrics.json').write_text(json.dumps(m,indent=2));print(m)
if __name__=='__main__':main()
