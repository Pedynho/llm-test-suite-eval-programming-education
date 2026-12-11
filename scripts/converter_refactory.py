"""Converte uma questao do conjunto Refactory (Hu et al., ASE 2019) para o
formato de corpus do pipeline. Apenas le e copia arquivos; nao executa codigo.

Uso (na raiz do projeto):
    python -I tcc-piloto/scripts/converter_refactory.py \
        tcc-piloto/dados-externos/refactory/data.zip 5 top_k_refactory

Gera corpus/<destino>/:
    enunciado.md        description.txt original + assinatura da referencia
    referencia.py       code/reference/reference.py, sem alteracoes
    testes_oficiais.py  um teste por par ans/input_NNN.txt / ans/output_NNN.txt
    submissoes/*.py     code/correct/*.py e code/wrong/*.py, com code/global.py
                        (se existir) prefixado, como no ambiente do Refactory
    manifesto.csv       arquivo original, rotulo do Refactory e sha256
                        (com --deduplicar: tambem as copias removidas e de
                        qual submissao mantida cada uma e copia)

--deduplicar: mantem so a primeira submissao (ordem: correct, depois wrong,
por nome) de cada conteudo identico (sha256 do arquivo original).

A pasta code/fail/ nao e usada: contem copias de arquivos de code/wrong/.
"""
import csv
import hashlib
import re
import shutil
import sys
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def ler(zf: zipfile.ZipFile, nome: str) -> str:
    return zf.read(nome).decode("utf-8", errors="replace")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    deduplicar = "--deduplicar" in sys.argv
    zip_path, questao, destino = Path(args[0]), args[1], args[2]
    pref = f"data/question_{questao}/"
    saida = RAIZ / "corpus" / destino
    if saida.exists():
        sys.exit(f"{saida} ja existe; apague antes de reconverter.")
    (saida / "submissoes").mkdir(parents=True)

    with zipfile.ZipFile(zip_path) as zf:
        nomes = set(zf.namelist())
        referencia = ler(zf, pref + "code/reference/reference.py")
        assinatura = re.search(r"^def .*?:", referencia, re.M).group(0)
        descricao = ler(zf, pref + "description.txt").strip()
        (saida / "referencia.py").write_text(referencia.rstrip() + "\n")
        (saida / "enunciado.md").write_text(
            f"{descricao}\n\nAssinatura: `{assinatura.rstrip(':')}`\n")

        funcao = re.match(r"def (\w+)", assinatura).group(1)
        entradas = sorted(n for n in nomes if re.fullmatch(pref + r"ans/input_\d+\.txt", n))
        testes = [f"from codigo.alvo import {funcao}\n"]
        for e in entradas:
            num = re.search(r"input_(\d+)", e).group(1)
            chamada = ler(zf, e).strip()
            esperado = ler(zf, pref + f"ans/output_{num}.txt").strip()
            testes.append(f"\ndef test_oficial_{num}():\n    assert {chamada} == {esperado}\n")
        (saida / "testes_oficiais.py").write_text("".join(testes))

        prefixo = ""
        if pref + "code/global.py" in nomes:
            prefixo = ler(zf, pref + "code/global.py").strip() + "\n\n"

        linhas, vistos = [], {}
        for rotulo in ("correct", "wrong"):
            for n in sorted(x for x in nomes
                            if re.fullmatch(pref + f"code/{rotulo}/[^/]+\\.py", x)):
                original = zf.read(n)
                nome = Path(n).name
                sha = hashlib.sha256(original).hexdigest()
                copia_de = vistos.get(sha, "")
                mantida = not (deduplicar and copia_de)
                vistos.setdefault(sha, Path(nome).stem)
                if mantida:
                    (saida / "submissoes" / nome).write_text(
                        prefixo + original.decode("utf-8", errors="replace"))
                linhas.append({"submissao": Path(nome).stem, "arquivo_original": n,
                               "rotulo_refactory": rotulo, "sha256_original": sha,
                               "mantida": mantida, "copia_de": copia_de})

    with (saida / "manifesto.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]))
        w.writeheader(); w.writerows(linhas)
    sha_zip = hashlib.sha256(zip_path.read_bytes()).hexdigest()
    (saida / "ORIGEM.md").write_text(
        f"Refactory (Hu et al., ASE 2019), question_{questao}.\n"
        f"Fonte: https://github.com/githubhuyang/refactory (data.zip, sha256 {sha_zip}).\n"
        f"Convertido por scripts/converter_refactory.py. {len(entradas)} casos de teste oficiais; "
        f"{sum(l['rotulo_refactory'] == 'correct' for l in linhas)} corretas e "
        f"{sum(l['rotulo_refactory'] == 'wrong' for l in linhas)} incorretas segundo o Refactory.\n"
        + (f"Deduplicado por sha256: mantidas {sum(l['mantida'] for l in linhas)} submissoes distintas "
           f"({sum(l['mantida'] and l['rotulo_refactory'] == 'correct' for l in linhas)} corretas, "
           f"{sum(l['mantida'] and l['rotulo_refactory'] == 'wrong' for l in linhas)} incorretas); "
           f"{sum(not l['mantida'] for l in linhas)} copias identicas removidas.\n" if deduplicar else "")
        + (f"Cada submissao recebeu o conteudo de code/global.py prefixado.\n" if prefixo else ""))
    print(f"{saida}: {sum(l['mantida'] for l in linhas)} submissoes "
          f"(de {len(linhas)}), {len(entradas)} testes oficiais")


if __name__ == "__main__":
    main()
