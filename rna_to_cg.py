import sys
from Bio.PDB import PDBIO, PDBParser, Select

class Filter(Select):
    CG_pur= {"N9", "C2", "C6"}
    CG_pyr= {"N1", "C2", "C4"}
    CG_bb= {"P", "C4'"}
    RNA_pur= {"A", "G", "ADE", "GUA", "rA", "rG"}
    RNA_pyr= {"C", "U", "CYT", "URA", "rC", "rU", "CBV"}

    def accept_residue(self, residue):
        name = residue.get_resname().strip()
        if name in self.RNA_pur or name in self.RNA_pyr:
            return True
        return False

    def accept_atom(self, atom):
        name = atom.get_name().strip()
        resname = atom.get_parent().get_resname().strip()
        if resname in self.RNA_pur:
            return name in self.CG_pur or name in self.CG_bb
        if resname in self.RNA_pyr:
            return name in self.CG_pyr or name in self.CG_bb
        return False

    def conv_rna_cg(self, input_pdb, output_pdb):
        structure = PDBParser(QUIET=True).get_structure("RNA", input_pdb)
        io = PDBIO()
        io.set_structure(structure)
        io.save(output_pdb, self)
        print(f"1")

if __name__ == "__main__":
    filtr = Filter()
    filtr.conv_rna_cg(sys.argv[1], sys.argv[2])