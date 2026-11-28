# transformer-bioinf3

| plik | zawartość|
|---|---|
| `rna_to_cg.py` | skrypt 1 (Konwersja struktury pełnoatomowej do postaci gruboziarnistej.) |
| `cg_to_rna.py` | skrypt 2 (Odbudowa struktury pełnoatomowej.)|
| `templates/` | pełnoatomowe szablony nukleotydów `A.pdb`, `C.pdb`, `G.pdb`, `U.pdb` |
| `430D.pdb` | struktura RNA z PDB; input `rna_to_cg.py` |
| `430D_r.pdb` | output `rna_to_cg.py`; input `cg_to_rna.py` |
| `430D_rec.pdb` | output `cg_to_rna.py` |

Wszystkie komendy należy uruchamiać w katalogu wraz z skryptami, strukturami oraz z szablonami nukleotudów.

Przykład wywołania `rna_to_cg.py`:
```
python rna_to_cg.py --input 430D.pdb --output 430D_r.pdb
python rna_to_cg.py 430D.pdb 430D_r.pdb
```
W terminalu wyświetli się 1, jeśli kod zadziała; inaczej nic nie zwróci.

Przykład wywołania `cg_to_rna.py`:
```
python cg_to_rna.py --input 430D_r.pdb --output 430D_rec.pdb
python cg_to_rna.py 430D_r.pdb 430D_rec.pdb
```
W terminalu wyświetli się 1 oraz liczbę atomów w odbudowanej strukturze, jeśli kod zadziała; inaczej nic nie zwróci.

Struktura w PyMOL po nałożeniu na siebie 430D.pdb i 430D_rec.pdb
<img width="628" height="461" alt="image" src="https://github.com/user-attachments/assets/8be36334-b1f4-4a89-a104-f224c82ee6f0" />
```
Executive: RMSD =    0.557 (620 to 620 atoms)
```
RMSD> 0

Może to wynikać z tego, że 5 atomów modelu uproszczonego nie wystarcza do dokładnego odtworzenia nukleotydu, bo brakujące atomy pochodzą ze sztywnego szablonu, który nie oddaje rzeczywistej konformacji każdego nukleotydu (np. inne wartości kątów torsyjnych). Więc wszystko, co leży między `P` a `C4'` i między `C4'` a zasadą, jest brane z szablonu.
