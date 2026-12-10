"""Add the three constituent parts of the Constitution that konstitucija/ lacked.

    python -X utf8 tools/constitution/append.py <download dir> [--commit]

Article 150 names four constituent parts of the Constitution. konstitucija/ held only the fourth, the 2004
Constitutional Act on membership of the European Union (sudedamoji-4-es.md). This adds the other three, from the
Seimas's official text of the Constitution (SOURCE below):

    sudedamoji-1-valstybe.md         1991-02-11 Constitutional Law "On the State of Lithuania" (Nr. I-1051)
    sudedamoji-2-nesijungimas.md     1992-06-08 Constitutional Act "On the Non-Alignment of the Republic of
                                     Lithuania with Post-Soviet Eastern Unions" (Nr. I-2622)
    sudedamoji-3-isigaliojimas.md    1992-10-25 Law "On the Procedure for the Entry into Force of the Constitution"

The script downloads the page into <download dir>/lrs-konstitucija.htm (unless already there; it is in
windows-1257), prints its sha256, and writes each part as `# ` plus its title (the two heading lines joined), then
one line per paragraph down to its closing signature, number and date, as the page gives them. Page navigation
lines are left out.

--commit makes one correction commit on top of HEAD with git plumbing (temporary index; the work tree is not
used): author and committer Lexifina, author date noon in Vilnius on 1992-11-02 (the day the Constitution, with
these parts, came into force), committer date now and never before HEAD's; a second commit adds this tool. It does
not push.
"""
import hashlib
import html
import os
import re
import subprocess
import sys
import time
import urllib.request

SOURCE = "https://www.lrs.lt/home/Konstitucija/Konstitucija.htm"
SUPERSEDES = "ce28577dbee8dc14fd845182e77a126785098e93"
IN_FORCE = "1992-11-02"
PARTS = (
    ("sudedamoji-1-valstybe.md", "DĖL LIETUVOS VALSTYBĖS"),
    ("sudedamoji-2-nesijungimas.md", "DĖL LIETUVOS RESPUBLIKOS NESIJUNGIMO Į POSTSOVIETINES RYTŲ SĄJUNGAS"),
    ("sudedamoji-3-isigaliojimas.md", "DĖL LIETUVOS RESPUBLIKOS KONSTITUCIJOS ĮSIGALIOJIMO TVARKOS"),
    (None, "DĖL LIETUVOS RESPUBLIKOS NARYSTĖS EUROPOS SĄJUNGOJE"),
)
NAV = {"Į pradžią", "Į turinį"}


def git(*args, inp=None, env=None):
    r = subprocess.run(["git", *args], input=inp, capture_output=True, env=env, check=True)
    return r.stdout.decode("utf-8").strip()


def lines_of(page):
    t = re.sub(r"(?is)<script.*?</script>|<style.*?</style>|<head.*?</head>", "", page)
    t = re.sub(r"\s+", " ", t)
    s = re.sub(r"(?i)<br\s*/?>|</?(p|div|h\d|tr|li|table)\b[^>]*>", "\n", t)
    s = re.sub(r"[ \t\xa0]+", " ", html.unescape(re.sub(r"<[^>]+>", "", s)))
    return [l.strip() for l in s.split("\n") if l.strip()]


def parts(lines):
    # the first occurrence of each title after the Constitution's own text (the page ends with a table of contents)
    starts = []
    for _, title in PARTS:
        starts.append(next(i for i in range(len(lines)) if lines[i] == title and (not starts or i > starts[-1])))
    out = {}
    for n, (name, title) in enumerate(PARTS[:3]):
        head = lines[starts[n] - 1]
        body = [l for l in lines[starts[n] + 1:starts[n + 1] - 1] if l not in NAV]
        out[name] = "# %s %s\n%s\n" % (head, title, "\n".join(body))
    return out


def main():
    path = os.path.join(sys.argv[1], "lrs-konstitucija.htm")
    if not os.path.exists(path):
        req = urllib.request.Request(SOURCE, headers={"User-Agent": "Mozilla/5.0"})
        open(path, "wb").write(urllib.request.urlopen(req, timeout=60).read())
    raw = open(path, "rb").read()
    sha = hashlib.sha256(raw).hexdigest()
    files = parts(lines_of(raw.decode("cp1257")))
    print("sha256", sha, {k: v.count("\n") for k, v in files.items()})
    if "--commit" not in sys.argv:
        return
    head = git("rev-parse", "HEAD")
    floor = int(git("log", "-1", "--format=%ct", head))
    index = os.path.join(git("rev-parse", "--git-dir"), "constitution.index")
    env = dict(os.environ, GIT_INDEX_FILE=index)

    def commit(paths, msg, adate, n):
        git("read-tree", head, env=env)
        for p, data in paths.items():
            blob = git("hash-object", "-w", "--stdin", inp=data)
            git("update-index", "--add", "--cacheinfo", "100644,%s,%s" % (blob, p), env=env)
        stamp = max(int(time.time()), floor) + n
        cenv = dict(os.environ, GIT_AUTHOR_NAME="Lexifina", GIT_AUTHOR_EMAIL="lithuania-law@lexifina.com",
                    GIT_AUTHOR_DATE=adate or "%d +0000" % stamp, GIT_COMMITTER_NAME="Lexifina",
                    GIT_COMMITTER_EMAIL="lithuania-law@lexifina.com", GIT_COMMITTER_DATE="%d +0000" % stamp)
        return git("commit-tree", git("write-tree", env=env), "-p", head, "-m", msg, env=cenv)

    names = ["konstitucija/" + n for n in files]
    msg = (
        "Correction: Konstitucija, the three constituent parts named in Article 150\n\n"
        "Article 150 makes four acts constituent parts of the Constitution; konstitucija/ held only the 2004\n"
        "Constitutional Act on membership of the European Union. This adds the other three, in force with the\n"
        "Constitution from 1992-11-02:\n\n"
        "- 1991 m. vasario 11 d. Konstitucinis įstatymas „Dėl Lietuvos valstybės“ (Nr. I-1051)\n"
        "- 1992 m. birželio 8 d. Konstitucinis aktas „Dėl Lietuvos Respublikos nesijungimo į postsovietines\n"
        "  Rytų sąjungas“ (Nr. I-2622)\n"
        "- 1992 m. spalio 25 d. Įstatymas „Dėl Lietuvos Respublikos Konstitucijos įsigaliojimo tvarkos“\n\n"
        "Official text from the Seimas (%s, sha256 %s).\n"
        "None has been amended. tools/constitution/append.py recreates this commit.\n\n"
        "Kind: correction\nKind: constitution\nIn-force: %s\nCorrects: Konstitucija %s..\nSupersedes: %s\n"
        "Reason: constituent parts named in Art. 150 were missing\nAct-path: konstitucija\n%s\nSource: %s\n"
        % (SOURCE, sha, IN_FORCE, IN_FORCE, SUPERSEDES, "\n".join("Files: " + n for n in names), SOURCE)
    )
    head = commit({p: files[p.split("/")[1]].encode("utf-8") for p in names}, msg, IN_FORCE + " 12:00:00 +0200", 0)
    print("correction", head)
    tool = open(os.path.abspath(__file__), "rb").read().replace(b"\r\n", b"\n")
    head = commit({"tools/constitution/append.py": tool},
                  "Konstitucija: the tool that adds the constituent parts\n\n"
                  "tools/constitution/append.py fetches the Seimas's text of the Constitution, writes the three\n"
                  "constituent parts and makes the commit before this one.\n\nKind: documentation\n", None, 1)
    os.remove(index)
    git("update-ref", "refs/heads/main", head)
    print("main", head)


if __name__ == "__main__":
    main()
