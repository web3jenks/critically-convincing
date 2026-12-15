"""Run from anywhere using Python 3 and the standard library."""
import re, sys, zipfile
from pathlib import Path
from itertools import product
from xml.etree import ElementTree
root = Path(__file__).resolve().parents[1]
skill = root / "skills/critically-convincing"
sys.path.insert(0, str(skill / "scripts"))
from syllogism import counterexample

if not __debug__:
    sys.exit("Run without -O so assertions execute")
for d in (".agents", ".claude"):
    assert (root/d/"skills"/skill.name).resolve() == skill
instructions = (skill/"SKILL.md").read_text()
assert instructions.startswith("---\nname: critically-convincing\ndescription:")
for link in re.findall(r'\]\((references/[^)]+)\)', instructions):
    assert (skill/link).is_file(), link
research = (skill/"references/research.md").read_text()
assert list(map(int,re.findall(r'^(\d+)\. \[',research,re.M))) == list(range(1,34))
print("PASS discovery links, local references and 33 numbered citations")

# Independent oracle using sets of individuals rather than regions.
def truth(letter,x,y):
    return dict(A=x<=y, E=x.isdisjoint(y), I=bool(x&y), O=bool(x-y))[letter]

def refutes(mood,fig,sets):
    s,m,p=sets
    major,minor=[((m,p),(s,m)),((p,m),(s,m)),((m,p),(m,s)),((p,m),(m,s))][fig-1]
    return truth(mood[0],*major) and truth(mood[1],*minor) and not truth(mood[2],s,p)

for required,total in [("",15),("SMP",24)]:
    valid=0
    for fig in range(1,5):
        for letters in product("AEIO",repeat=3):
            mood="".join(letters)
            people=counterexample(mood,fig,required)
            if people is None:
                valid+=1
                continue
            sets=[{i for i,person in enumerate(people) if c in person} for c in "SMP"]
            assert not required or all(sets)
            assert refutes(mood,fig,sets), (mood,fig)
    assert valid==total
    print("PASS 256 forms,",valid,"valid,",256-valid,"witnesses checked, nonempty classes required:",required or "none")
assert len(counterexample("AAA",2,"SMP"))==2
assert counterexample("AAA",1) is None
assert 400*15 + 90*20 + 600 == 8400 and (10000-8400)/10000 == .16
assert 600-90==510
html=(root/"docs/index.html").read_text()
assert re.findall(r'<section id="p(\d+)"',html)==[str(i) for i in range(1,56)]
for i,part in enumerate(html.split('<section id=')[1:],1):
    assert re.findall(r'href="#p(\d+)"',part)==([str(i-1)] if i>1 else [])+[str(i%55+1)]
sources=re.findall(r'href="(https://[^"]+)"',html)
assert len(set(sources))==4 and all(url in research for url in sources)
for name,count in [('fastbook',55),('full-book',44)]:
    raw=(root/'books'/(name+'.pdf')).read_bytes()
    assert len(re.findall(rb'/Type\s*/Page\b',raw))==count
with zipfile.ZipFile(root/'books/full-book.epub') as book:
    assert book.testzip() is None
    for path in book.namelist():
        if path.endswith(('.xhtml','.opf','.ncx')): ElementTree.fromstring(book.read(path))
    assert 'EPUB/text/ch014.xhtml' in book.namelist()
print("PASS worked example, navigation, four research links, both PDF page counts and EPUB integrity")
