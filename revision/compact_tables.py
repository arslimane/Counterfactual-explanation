"""Make generated LaTeX tables fit the text width: compact +-, scriptsize, resizebox."""
import re
import sys
from pathlib import Path

d = Path(sys.argv[1] if len(sys.argv) > 1 else "D:/SOCEG_revision/tex_tables")
for f in sorted(d.glob("tab_*.tex")):
    s = f.read_text(encoding="utf-8")
    s = re.sub(r"(-?\d+(?:\.\d+)?) \$\\pm\$ (-?\d+(?:\.\d+)?)", r"$\1{\\pm}\2$", s)
    s = re.sub(r"\\footnotesize\n\\begin\{tabular\*\}\{\\textwidth\}\{@\{\\extracolsep\\fill\}([^}]*)\}",
               lambda m: "\\footnotesize\n\\resizebox{\\textwidth}{!}{%\n\\begin{tabular}{@{}" + m.group(1) + "@{}}", s)
    s = s.replace("\\end{tabular*}", "\\end{tabular}%\n}")
    if "\\resizebox" in s:
        # sn-jnl's \botrule breaks inside \resizebox; booktabs' \bottomrule does not
        for a, b in (("\\toprule", "\\rtoprule"), ("\\midrule", "\\rmidrule"),
                     ("\\bottomrule", "\\rbotrule"), ("\\botrule", "\\rbotrule")):
            s = s.replace(a, b)
    f.write_text(s, encoding="utf-8")
    print(f.name, "resizebox" in s)
