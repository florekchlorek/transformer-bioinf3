from logging import Filter
import sys
from Bio.PDB import PDBIO, PDBParser, Superimposer

CG_ATOMS = {"A": ["P", "C4'", "N9", "C2", "C6"], "G": ["P", "C4'", "N9", "C2", "C6"],
            "C": ["P", "C4'", "N1", "C2", "C4"], "U": ["P", "C4'", "N1", "C2", "C4"]}
MODIFIED = {"CBV": "C"}

parser = PDBParser(QUIET=True)


def conv_cg_rna(input_pdb, output_pdb, templates_dir="templates"):
    structure = parser.get_structure("CG", input_pdb)

    for residue in list(structure.get_residues()):
        nt = MODIFIED.get(residue.get_resname().strip(), residue.get_resname().strip())
        if nt not in CG_ATOMS:
            residue.get_parent().detach_child(residue.id)
            continue
        template = next(parser.get_structure(nt, f"{templates_dir}/{nt}.pdb").get_residues())

        names = [n for n in CG_ATOMS[nt] if n in residue]
        sup = Superimposer()
        sup.set_atoms([residue[n] for n in names], [template[n] for n in names])

        for atom in template:
            if atom.get_name() in names:
                continue
            if "P" not in names and atom.get_name() in ("P", "OP1", "OP2"):
                continue
            residue.add(atom)
        sup.apply([a for a in residue if a.get_name() not in names])
        residue.resname = nt

    io = PDBIO()
    io.set_structure(structure)
    io.save(output_pdb)
    print(f"1, {len(list(structure.get_atoms()))} atoms")

if __name__ == "__main__":
    conv_cg_rna(sys.argv[1], sys.argv[2])