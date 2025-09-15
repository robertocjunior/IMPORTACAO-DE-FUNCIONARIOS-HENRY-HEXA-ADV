# IMPORTACAO-DE-FUNCIONARIOS-HENRY-HEXA-ADV

Este repositório contém um utilitário em Python para automatizar a atualização do arquivo de colaboradores utilizado no sistema **Henry Hexa ADV**.

## 🚀 Passo a Passo de Uso

### 1. Baixar os arquivos de referência do Henry Hexa ADV
1. Acesse o sistema **Henry ADV Hexa** pela interface web.
2. No menu, vá até **DADOS > EXPORTAÇÃO > COLABORADORES**.
3. Faça o download do arquivo `rep_colaborador.txt` (ele contém os registros atuais e o hash final).

### 2. Preparar a planilha de colaboradores
Você deve preparar um arquivo Excel chamado **`COLABORADORES.xlsx`** com a seguinte estrutura de colunas:

| CPF         | NOME                           | PIS         |
|-------------|--------------------------------|-------------|
| 12345678901 | EXEMPLO DE NOME                | 12345678902 |
| 01987654321 | OUTRO EXEMPLO DE NOME          | 03987654321 |
| ...         | ...                            | ...         |

⚠️ É importante que os nomes das colunas estejam exatamente como acima: **CPF, NOME, PIS**.

### 3. Estrutura do projeto
No seu repositório local, a estrutura de pastas deve ser:

```
📂 IMPORTACAO-DE-FUNCIONARIOS-HENRY-HEXA-ADV
 ┣ 📂 input/
 ┃ ┣ COLABORADORES.xlsx
 ┃ ┗ rep_colaborador.txt
 ┣ 📂 output/   (será criada automaticamente)
 ┣ gerar_txt_colaboradores.py
 ┗ requirements.txt
```

- Coloque o arquivo **COLABORADORES.xlsx** e **rep_colaborador.txt** dentro da pasta `input/`.
- O script criará a pasta `output/` automaticamente para salvar o resultado.

### 4. Instalar dependências
No terminal, dentro da pasta do projeto, execute:

```bash
pip install -r requirements.txt
```

### 5. Executar o script
Ainda no terminal, rode:

```bash
python gerar_txt_colaboradores.py
```

Isso irá gerar o arquivo atualizado `todos_colaboradores.txt` dentro da pasta `output/`.

### 6. Importar no Henry Hexa ADV
- Acesse novamente o sistema Henry ADV Hexa.  
- Vá em **DADOS > IMPORTAÇÃO**.
- Faça o upload do arquivo `todos_colaboradores.txt` gerado na pasta `output`.

## ℹ️ Observações importantes
- O script **mantém todos os registros originais** do `rep_colaborador.txt`.  
- Ele **adiciona** os colaboradores da planilha `COLABORADORES.xlsx`.  
- O **hash final do arquivo** é preservado e recolocado como última linha.  
- Recomenda-se sempre **baixar uma versão atualizada** do `rep_colaborador.txt` antes de rodar o script.  