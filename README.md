# Organizador de Pastas

Projeto em Python para organizar automaticamente os arquivos da pasta **Downloads** em categorias, além de permitir a remoção de arquivos antigos com opção de simulação.

## Sobre o projeto

O Organizador de Pastas foi criado para facilitar a limpeza da pasta Downloads, separando arquivos por tipo e ajudando a manter o computador mais organizado.

O programa funciona por meio de um menu no terminal, onde o usuário pode escolher entre:

- Organizar os arquivos da pasta Downloads
- Remover arquivos antigos
- Sair do programa

## Funcionalidades

### Organização automática

O script cria pastas dentro de Downloads e move os arquivos conforme suas extensões:

| Pasta | Extensões |
| --- | --- |
| Documentos | `.docx`, `.txt` |
| PDF | `.pdf` |
| Imagens | `.jpg`, `.jpeg`, `.png`, `.gif` |
| Videos | `.mp4`, `.avi`, `.mkv` |
| Audios | `.mp3`, `.wav`, `.ogg` |
| Programas | `.exe`, `.msi` |
| Outros | Arquivos que não se encaixam nas categorias acima |

### Remoção de pastas vazias

Depois de organizar os arquivos, o programa remove automaticamente as pastas de categoria que ficaram vazias.

### Remoção de arquivos antigos

O usuário pode informar uma quantidade de dias para considerar um arquivo como antigo.

Exemplo:

```text
Digite o número de dias para considerar um arquivo como antigo: 30
```

Nesse caso, o programa verifica arquivos com mais de 30 dias desde a última modificação.

### Modo de simulação

Antes de apagar arquivos definitivamente, o programa permite simular a remoção.

Se o usuário escolher simular, o programa apenas mostra quais arquivos seriam removidos, sem apagá-los.

```text
Deseja simular a remoção dos arquivos? (s/n): s
```

## Tecnologias utilizadas

- Python 3
- Biblioteca `os`
- Biblioteca `shutil`
- Biblioteca `time`

Todas as bibliotecas utilizadas já fazem parte da biblioteca padrão do Python, então não é necessário instalar dependências externas.

## Como executar

1. Clone este repositório:

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
```

2. Entre na pasta do projeto:

```bash
cd seu-repositorio
```

3. Execute o arquivo principal:

```bash
python main.py
```

Em alguns sistemas, pode ser necessário usar:

```bash
python3 main.py
```

## Como usar

Ao executar o programa, o menu será exibido no terminal:

```text
1. Organizar arquivos
2. Remover arquivos antigos
3. Sair
```

Digite o número da opção desejada e pressione Enter.

### Opção 1: Organizar arquivos

Cria as pastas necessárias, move os arquivos para suas categorias e remove as pastas vazias.

### Opção 2: Remover arquivos antigos

Solicita a quantidade de dias e pergunta se você deseja simular a remoção.

Use a simulação primeiro para conferir quais arquivos seriam apagados.

### Opção 3: Sair

Encerra o programa.

## Estrutura sugerida

```text
organizador-de-pastas/
├── main.py
└── README.md
```

## Cuidados importantes

- O programa atua diretamente na pasta Downloads do usuário.
- A remoção de arquivos pode ser definitiva.
- Use o modo de simulação antes de remover arquivos antigos.
- Confira se não há arquivos importantes na pasta Downloads antes de executar a remoção real.

## Possíveis melhorias futuras

- Adicionar suporte a mais extensões de arquivos
- Criar uma interface gráfica
- Permitir escolher outra pasta além de Downloads
- Evitar conflito quando já existir um arquivo com o mesmo nome na pasta de destino
- Reconhecer extensões em letras maiúsculas, como `.PDF` ou `.JPG`
- Gerar um relatório com os arquivos organizados ou removidos

## Autor

Desenvolvido como projeto de organização automática de arquivos em Python.
