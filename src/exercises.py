def media(notas):
    if not notas or any(not 0<=n<=10 for n in notas):raise ValueError('Notas devem estar entre 0 e 10')
    return sum(notas)/len(notas)
def frequencias(temas):
    contagem={}
    for tema in temas:contagem[tema]=contagem.get(tema,0)+1
    return contagem
def resumo_turma(df):
    obrigatorias={'turma','nota'}
    if not obrigatorias.issubset(df.columns):raise ValueError('Colunas ausentes')
    return df.dropna(subset=['nota']).groupby('turma').nota.agg(['count','mean']).round(2)
