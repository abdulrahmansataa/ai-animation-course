"""Build present.html (slideshow, no quiz) from the lesson data in index.html."""
import pathlib, re
here = pathlib.Path(__file__).parent
src = (here / "index.html").read_text(encoding="utf-8")
c = re.search(r"^const C=.*?;$", src, re.M).group(0)
a = src.index("const M=[")
b = src.index("\n];", a) + 3
tpl = (here / "present_template.html").read_text(encoding="utf-8")
(here / "present.html").write_text(tpl.replace("/*DATA*/", c + "\n" + src[a:b]), encoding="utf-8")
print("present.html written")
