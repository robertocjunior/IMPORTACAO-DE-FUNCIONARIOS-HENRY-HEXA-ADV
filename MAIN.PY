import os
import pandas as pd

def atualizar_txt_colaboradores():
    # Pastas
    pasta_input = "input"
    pasta_output = "output"

    # Criar pastas se não existirem
    os.makedirs(pasta_input, exist_ok=True)
    os.makedirs(pasta_output, exist_ok=True)

    # Arquivos esperados
    arquivo_excel = os.path.join(pasta_input, "COLABORADORES.xlsx")
    arquivo_txt_ref = os.path.join(pasta_input, "rep_colaborador.txt")
    arquivo_saida = os.path.join(pasta_output, "rep_colaborador.txt")

    # Verifica se arquivos existem
    if not os.path.exists(arquivo_excel):
        print(f"❌ Arquivo {arquivo_excel} não encontrado!")
        return
    if not os.path.exists(arquivo_txt_ref):
        print(f"❌ Arquivo {arquivo_txt_ref} não encontrado!")
        return

    # Ler planilha
    df = pd.read_excel(arquivo_excel)

    # Ler registros e hash do arquivo original
    with open(arquivo_txt_ref, "r", encoding="utf-8") as f:
        linhas_ref = f.read().strip().splitlines()
    hash_final = linhas_ref[-1]  # última linha é o hash
    registros_existentes = linhas_ref[:-1]  # tudo menos o hash

    # Criar novos registros a partir da planilha
    novos_registros = [
        f"1+1+I[{row['CPF']}[{row['NOME']}[0[1[{row['PIS']}"
        for _, row in df.iterrows()
    ]

    # Juntar registros antigos + novos + hash final
    todos_registros = registros_existentes + novos_registros + [hash_final]

    # Salvar arquivo final
    with open(arquivo_saida, "w", encoding="utf-8") as f:
        f.write("\n".join(todos_registros))

    print(f"✅ Arquivo atualizado com sucesso em: {arquivo_saida}")


if __name__ == "__main__":
    atualizar_txt_colaboradores()
