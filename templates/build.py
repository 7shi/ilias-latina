"""Static site builder for ilias-latina.

Reads the section files of the four editions in texts/EDITION/NNN-*.md
(built by `make join` in texts/ from the page files in ocr/), their
README.md and INDEX.md, and generates:

- dist/index.html                   landing page
- dist/ilias/index{,-ja}.html       the contents of the poem: the books with
                                    their verses and a summary in a line
                                    (commentary/BOOKS.tsv)
- dist/ilias/NN{,-en,-ja}.html      the poem book by book: the Latin of The
                                    Latin Library (texts/ilias.txt), and the
                                    English and Japanese translation with
                                    commentary (commentary/{en,ja}/NN/), with
                                    an anchor for each verse (#v123)
- dist/ilias/NN-{en,ja}-reading.html
                                    the readings of the Latin word by word
                                    (reading/{en,ja}/NN/), with the same
                                    anchors and the translation of each
                                    verse from the commentary
- dist/ilias/names{,-ja}.html       all the proper names, a row per person,
                                    place or word (commentary/PROPER_NOUN.tsv),
                                    each with the books it is found in,
                                    linked to its row in the table of the
                                    book (commentary/{en,ja}/PROPER_NOUN.md)
                                    at the end of the commentary (#n-achilles)
- dist/overview{,-en,-ja}.html       the overview of the editors' views
                                    (texts/OVERVIEW.md) and its
                                    translations, with an anchor for each
                                    numbered section (#s1)
- dist/texts/EDITION/index.html     per-edition page: the overview from the
                                    edition's README.md and its files
- dist/texts/EDITION/NNN-NAME.html  per-file page: the transcription, with
                                    an anchor for each printed page (#p-515,
                                    #p-xli) and each verse of the edition's
                                    own numbering (#v123)
- dist/texts/EDITION/NNN-NAME-{en,ja}.html
                                    its English and Japanese translations,
                                    from translations/{en,ja}/EDITION/, with
                                    the same anchors
- dist/assets/                      static assets (style.css)

Links in the Markdown that point to a file published on the site are
rewritten to its page; links to any other file of the repository point to
it on GitHub on the landing pages and are dropped elsewhere.  See
README.md.
"""

from __future__ import annotations

import html
import os
import re
import shutil
import unicodedata
import xml.etree.ElementTree as etree
from dataclasses import dataclass, field
from pathlib import Path

import markdown as md
from jinja2 import Environment, FileSystemLoader, select_autoescape
from markdown.extensions import Extension
from markdown.treeprocessors import Treeprocessor

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = ROOT / "templates"
STATIC_DIR = TEMPLATES_DIR / "static"
DIST_DIR = ROOT / "dist"
TEXTS_DIR = ROOT / "texts"
TRANSLATIONS_DIR = ROOT / "translations"
INDEX_MD = ROOT / "src" / "INDEX.md"
REPO_URL = "https://github.com/7shi/ilias-latina"
SITE_TITLE = "Ilias Latina"

# The words of the site itself in each language.
UI = {
    "en": {
        "site_title": "Ilias Latina",
        "home": "index.html",
        "editions": "Editions",
        "overview": "Overview",
        "footer": "Transcriptions of public-domain scans on the Internet Archive, checked against the page images.",
        "source": "Source on GitHub",
        "edition": "Edition",
        "contents": "Contents of the volume",
        "contents_note": "{total} pages in the scan; the parts published here are linked.",
        "variants": {"": "Latin", "en": "English", "ja": "Japanese"},
        # The tabs of a book of the poem, where each language has two pages.
        "poem_variants": {"": "Latin", "en": "English (commentary)", "en-reading": "English (reading)", "ja": "Japanese (commentary)", "ja-reading": "Japanese (reading)"},
        "draft_note": "Draft translation; only the names and the items listed in the proofreading logs have been checked.",
        "sic_title": "Printed: {printed}",
        "sic_added": "Missing in the original edition",
        "sic_footer": '<span class="sic">Highlighted</span> words correct a misprint in the original edition; the printed form is shown on hover.',
        "permalink": "Permalink to this verse",
        "poem": "Commentary and reading",
        "poem_heads": ["Book", "Verses", "Summary"],
        "poem_intro": 'The Latin text of <a href="https://www.thelatinlibrary.com/ilias.html">The Latin Library</a> in 24 books, with an English translation and commentary and its Japanese translation.  The commentary draws together the notes of the four editions.  A reading in each language follows the Latin word by word.',
        "book": "Book {n}",
        "summary": "Summary",
        "ll_source": 'The Latin text of <a href="https://www.thelatinlibrary.com/ilias.html">The Latin Library</a>, with its numbering of the verses.',
        "commentary_note": 'The translation and commentary were made with LLMs from the Latin, the notes of the editions and the Greek of the <i>Iliad</i>, and proofread; see the <a href="{url}">record of their production</a>.',
        "reading_note": 'The Latin is read in the order of the verse, one word at a time, from what is already known to what is new. The readings were drafted with LLMs from the English commentary and corrected by hand; see the <a href="{url}">record of their production</a>.',
        "to_reading": "Reading",
        "names": "Proper names",
        "names_heads": ["Latin", "English", "Description", "Books"],
        "names_intro": "The proper names of the commentary, a row for each person, place or word; namesakes have a row each. The numbers of the books lead to the table of the proper names at the end of the commentary of each book, where each is listed with its verses and sections.",
        "to_commentary": "Commentary",
        "ll_signs": {"supplied": "Supplied by the editor", "missing": "Missing verse", "doubtful": "Doubtful reading"},
        "ll_footer": '<span class="ll-sign">Highlighted</span> signs are those of The Latin Library: &lt;que&gt; a word supplied, &lt;&gt; a missing verse, * a doubtful reading; their meaning is shown on hover.',
        "license_heading": "License",
        "license": 'The editions are in the public domain.  The transcriptions and translations on this site, like the rest of the repository, are dedicated to the public domain under <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0 1.0</a>: they may be used, including copying and changing them, without asking permission.',
    },
    "ja": {
        "site_title": "イリアス・ラティナ",
        "home": "index-ja.html",
        "editions": "校訂版",
        "overview": "概説",
        "footer": "Internet Archive で公開されているパブリックドメインのスキャンの翻刻（ページ画像と照合済み）。",
        "source": "GitHub のソース",
        "edition": "校訂版",
        "contents": "巻の目次",
        "contents_note": "スキャンは{total}ページ。ここに収録した部分にはリンクを付した。",
        "variants": {"": "ラテン語", "en": "英語", "ja": "日本語"},
        "poem_variants": {"": "ラテン語", "en": "英語（解説）", "en-reading": "英語（読解）", "ja": "日本語（解説）", "ja-reading": "日本語（読解）"},
        "draft_note": "下訳です。人名と校正記録に挙げた項目のほかは未確認です。",
        "sic_title": "原著の表記: {printed}",
        "sic_added": "原著で欠落",
        "sic_footer": '<span class="sic">網掛け</span>の語は原著の誤植を正したもの。カーソルを載せると原著の表記を示す。',
        "permalink": "この詩行へのリンク",
        "poem": "解説・読解",
        "poem_heads": ["巻", "行", "あらすじ"],
        "poem_intro": '<a href="https://www.thelatinlibrary.com/ilias.html">The Latin Library</a> のラテン語本文を 24 巻に分けて掲げ、英語の訳と注釈、およびその日本語訳を付しています。注釈は4つの校訂版の注を参考に取りまとめたものです。また、ラテン語を語順に沿って一語ずつ読む読解を、英語と日本語で付しています。',
        "book": "第{n}巻",
        "summary": "あらすじ",
        "ll_source": '<a href="https://www.thelatinlibrary.com/ilias.html">The Latin Library</a> のラテン語本文。行番号も同サイトに従う。',
        "commentary_note": '訳と注釈は、LLM がラテン語本文と校訂版の注、『イリアス』のギリシア語をもとに英語で作成し、日本語に訳して校正したものです（<a href="{url}">制作の記録</a>）。',
        "reading_note": 'ラテン語を語順に沿って、既知のものから未知のものへ一語ずつ読んでいきます。LLM が日本語の注釈をもとに作成し、人手で校正したものです（<a href="{url}">制作の記録</a>）。',
        "to_reading": "読解",
        "names": "固有名詞",
        "names_heads": ["ラテン語", "英語", "日本語", "説明", "巻"],
        "names_intro": "解説に現れる固有名詞を、人物・場所・語ごとに 1 行にまとめた一覧です。同名の別人は行を分けています。巻の番号は、各巻の解説の末尾にある固有名詞の表につながり、そこには詩行と解説の箇所を載せています。",
        "to_commentary": "解説",
        "ll_signs": {"supplied": "校訂者による補い", "missing": "欠行", "doubtful": "疑わしい読み"},
        "ll_footer": '<span class="ll-sign">網掛け</span>は The Latin Library の記号：&lt;que&gt; は補った語、&lt;&gt; は欠けた行、* は疑わしい読み。カーソルを載せると意味を示す。',
        "license_heading": "ライセンス",
        "license": '底本の校訂版はパブリックドメインです。このサイトの翻刻と翻訳は、リポジトリのほかの内容と同じく <a href="https://creativecommons.org/publicdomain/zero/1.0/deed.ja">CC0 1.0</a>（パブリックドメイン提供）のもとで公開しており、許可を求めることなく、複製・改変を含め利用できます。',
    },
}

EDITIONS = ["2-lemaire", "3-baehrens", "4-plessis", "6-vollmer"]
# The variants of a text page: the transcription and its translations.
VARIANTS = ["", "en", "ja"]
ITEM_NOTE_RE = re.compile(r"\s*\(item \d+ of the \[Internet Archive\]\([^)]*\) list\)")
EDITION_LINK_RE = re.compile(r"\[(\d-([a-z]+))/\]\(")

PAGE_RE = re.compile(r"<!-- p\. (\[?[0-9IVXLC]+\]?) \((\d+)\) -->")
# A misprint, {{printed|fixed}} ({{printed\|fixed}} in a table row).
SIC_RE = re.compile(r"\{\{([^{}|]*?)\\?\|([^{}|]*)\}\}")
GENERATED_RE = re.compile(
    r"\s*Generated\s+by\s+`texts/scripts/join\.py`\s+from\s+\[[^\]]*\]\([^)]*\);"
    r"\s+see\s+\[README\.md\]\(README\.md\)\."
)
TABLE_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
# A block of short lines (quoted verse) keeps its line breaks; a block of
# long lines is wrapped prose.
VERSE_LINE_MAX = 64


@dataclass
class TextFile:
    edition: str
    name: str  # e.g. "003-ilias"
    section: str  # from INDEX.md, e.g. "text and notes"
    printed: str  # printed pages, e.g. "515–610"
    title: str = ""
    # The printed pages of each variant: "" the transcription, "en" and
    # "ja" its translations.
    pages: dict[str, list[dict]] = field(default_factory=dict)
    # The section in each language of the site: "en" from INDEX.md, "ja"
    # from the heading of the Japanese translation.
    sections: dict[str, str] = field(default_factory=dict)

    def srcs(self, variant: str) -> Path:
        if variant:
            return TRANSLATIONS_DIR / variant / self.edition / f"{self.name}.md"
        return TEXTS_DIR / self.edition / f"{self.name}.md"

    def outs(self, variant: str) -> str:
        suffix = f"-{variant}" if variant else ""
        return f"texts/{slug(self.edition)}/{self.name}{suffix}.html"

    @property
    def src(self) -> Path:
        return self.srcs("")

    @property
    def out(self) -> str:
        return self.outs("")


@dataclass
class Edition:
    key: str
    name: str  # README heading, e.g. "Lemaire (1824)"
    files: list[TextFile]
    # The name in each language of the site: "en" the README heading, "ja"
    # from the list of editions in translations/ja/README.md.
    names: dict[str, str] = field(default_factory=dict)

    @property
    def out(self) -> str:
        return f"texts/{slug(self.key)}/index.html"

    @property
    def out_ja(self) -> str:
        return f"texts/{slug(self.key)}/index-ja.html"

    def outs(self, lang: str) -> str:
        return self.out_ja if lang == "ja" else self.out


# The overview of the editors' views (texts/OVERVIEW.md), in Latin, and its
# translations: a page of each variant, like a section file.
OVERVIEW_SRCS = {
    "": TEXTS_DIR / "OVERVIEW.md",
    "en": TRANSLATIONS_DIR / "en" / "OVERVIEW.md",
    "ja": TRANSLATIONS_DIR / "ja" / "OVERVIEW.md",
}
# The opening note of a translation of the overview, which names its
# original; the tabs of the page do that on the site.
OVERVIEW_NOTE_RE = re.compile(r"(?:English translation of |\[[^\]]*\]\([^)]*\) の日本語訳).*?\n\n", re.S)
# A numbered section of the overview ("## 1. De carmine"), with the anchor
# #s1 on every variant.
OVERVIEW_SECTION_RE = re.compile(r"^## (\d+)\. (.*)$", re.M)


def overview_out(variant: str) -> str:
    return f"overview{'-' + variant if variant else ''}.html"


def slug(key: str) -> str:
    """The name of an edition on the site, without the number of the
    Internet Archive list that prefixes it in the repository."""
    return key.split("-", 1)[1]


def page_id(label: str) -> str:
    return "p-" + label.strip("[]").lower()


# The poem: the Latin of The Latin Library, in 24 books (`## N`, `N TEXT`),
# and its translations with commentary, a directory per book with the
# summary (README.md) and a file per section (NNNN.md: a heading, the
# verses with their translations in parentheses, then the commentary).
LL_TEXT = TEXTS_DIR / "ilias.txt"
COMMENTARY_DIR = ROOT / "commentary"
COMMENTARY_README = f"{REPO_URL}/blob/main/commentary/README.md"
# The readings of the Latin word by word, a file per section with the
# same names as the commentary (reading/{en,ja}/NN/NNNN.md).
READING_DIR = ROOT / "reading"
READING_README = f"{REPO_URL}/blob/main/reading/README.md"
# The pages of a book: the Latin, and in each language the translation
# with commentary and the reading.
POEM_VARIANTS = ["", "en", "en-reading", "ja", "ja-reading"]
# The summary of each book in a line, in English and Japanese.
BOOKS_TSV = COMMENTARY_DIR / "BOOKS.tsv"


@dataclass
class Book:
    number: int
    verses: list[tuple[int, str]]  # (number, Latin)
    # Each translation: the summary and the sections, each with its
    # heading, its first verse, its verses ({number: translation}) and
    # its commentary.
    summaries: dict[str, str] = field(default_factory=dict)
    lines: dict[str, str] = field(default_factory=dict)  # the summary in a line
    sections: dict[str, list[dict]] = field(default_factory=dict)
    readings: dict[str, list[dict]] = field(default_factory=dict)
    # The table of its proper names in each language ({"head", "rows"}),
    # and the anchor of each row, the same in both.
    names: dict[str, dict] = field(default_factory=dict)
    name_ids: list[str] = field(default_factory=list)
    # The anchor of each row on the page of all the names.
    name_links: list[str] = field(default_factory=list)

    def outs(self, variant: str) -> str:
        return f"ilias/{self.number:02d}{'-' + variant if variant else ''}.html"

    @property
    def span(self) -> str:
        return f"{self.verses[0][0]}–{self.verses[-1][0]}"


def poem_out(lang: str) -> str:
    """The contents of the poem, in English or Japanese."""
    return f"ilias/index{'-ja' if lang == 'ja' else ''}.html"


def load_books() -> list[Book]:
    books: list[Book] = []
    for line in LL_TEXT.read_text().splitlines():
        if line.startswith("## "):
            books.append(Book(int(line[3:]), []))
        elif m := re.match(r"(\d+) (.*)", line):
            books[-1].verses.append((int(m.group(1)), m.group(2)))
    lines = [line.split("\t") for line in BOOKS_TSV.read_text().splitlines()[1:]]
    lines = {int(n): {"en": en, "ja": ja} for n, en, ja in lines}
    for book in books:
        book.lines = lines[book.number]
        for lang in ("en", "ja"):
            d = COMMENTARY_DIR / lang / f"{book.number:02d}"
            book.summaries[lang] = (d / "README.md").read_text()
            book.sections[lang] = [parse_section(f) for f in sorted(d.glob("[0-9]*.md"))]
            d = READING_DIR / lang / f"{book.number:02d}"
            book.readings[lang] = [parse_reading(f) for f in sorted(d.glob("[0-9]*.md"))]
            assert [s["heading"] for s in book.readings[lang]] == [s["heading"] for s in book.sections[lang]]
    return books


def parse_section(path: Path) -> dict:
    """A section file of the commentary: its heading ("1–8 (*Iliad*
    1.1–7)"), the verses quoted (in the spelling of macron/ilias.txt), the
    translations of them, and the commentary after them."""
    heading, quote, body = path.read_text().split("\n\n", 2)
    lines = [re.sub(r"^> ?", "", line) for line in quote.split("\n")]
    latin, verses = {}, {}
    for i, line in enumerate(lines):
        if m := re.match(r"(\d+) (.*)", line):
            latin[int(m.group(1))] = m.group(2)
            verses[int(m.group(1))] = lines[i + 1].strip()[1:-1]  # without ( ) or （ ）
    heading = heading.removeprefix("### ")
    return {
        "heading": heading,
        "first": min(verses),
        "latin": latin,
        "verses": verses,
        "body": body.strip(),
    }


def parse_reading(path: Path) -> dict:
    """A section file of the readings: its heading, the same as in the
    commentary, then groups of verses ("#### Lines 4–5"), each with the
    verses quoted and the reading of them."""
    heading, *groups = path.read_text().split("\n#### ")
    parsed = []
    for g in groups:
        _, quote, body = g.split("\n\n", 2)
        verses = re.findall(r"^> (\d+) (.*)$", quote, re.M)
        assert verses, path
        parsed.append({"verses": [(int(n), latin) for n, latin in verses], "body": body.strip()})
    return {
        "heading": heading.strip().removeprefix("### "),
        "first": parsed[0]["verses"][0][0],
        "groups": parsed,
    }


def ll_signs(text: str, lang: str) -> str:
    """The Latin of a verse as HTML, with the editorial signs of The Latin
    Library highlighted and explained in their title: <que> a word
    supplied, <> a missing verse, *…* or a final * a doubtful reading."""
    titles = UI[lang]["ll_signs"]

    def sign(s: str, kind: str) -> str:
        return f'<span class="ll-sign" title="{titles[kind]}">{s}</span>'

    def repl(m: re.Match) -> str:
        kind = "missing" if m.group(0) == "<>" else "supplied" if m.group(1) else "doubtful"
        return sign(html.escape(m.group(0), quote=False), kind)

    text = text.replace("\\<", "<")
    pieces = re.split(r"(<(\w*)>|\*[^*\s][^*]*\*|(?<=\w)\*)", text)
    # re.split gives the text, then the sign and its group, in turn.
    out = []
    for i in range(0, len(pieces), 3):
        out.append(html.escape(pieces[i], quote=False))
        if i + 1 < len(pieces):
            out.append(repl(re.match(r"<(\w*)>|.*", pieces[i + 1], re.S)))
    return "".join(out)


def verse_table(rows: list[tuple[int, str, str | None]], lang: str) -> str:
    """A table of verses without a head: the number (the permalink of its
    verse, #v123), the Latin and, in a translation, the translation of the
    verse (already HTML)."""
    ui = UI[lang]
    translated = any(tr is not None for _, _, tr in rows)
    out = [f'<table class="verses{" translated" if translated else ""}">']
    out += ["<tbody>"]
    for n, latin, tr in rows:
        cells = [
            f'<td class="col-verse"><a href="#v{n}" title="{ui["permalink"]}">{n}</a></td>',
            f'<td class="col-text" lang="la">{ll_signs(latin, lang)}</td>',
        ]
        if translated:
            cells.append(f'<td class="col-translation">{tr}</td>')
        out.append(f'<tr id="v{n}">' + "".join(cells) + "</tr>")
    out += ["</tbody>", "</table>"]
    return "\n".join(out)


def section_link(href: str, label: str) -> str:
    """The link beside the heading of a section to the same section in the
    commentary or in the reading."""
    return f' <a class="section-link" href="{href}">{label} &rarr;</a>'


def render_book(book: Book, variant: str) -> str:
    """The body of a page of the poem: the Latin of the book, its summary
    and its sections, each with its verses and its commentary, or its
    reading."""
    out = book.outs(variant)
    if not variant:
        return verse_table([(n, latin, None) for n, latin in book.verses], "en")
    if variant.endswith("-reading"):
        return render_reading(book, variant.removesuffix("-reading"))
    other = os.path.basename(book.outs(variant + "-reading"))
    src = COMMENTARY_DIR / variant / f"{book.number:02d}" / "README.md"
    parts = [f'<h2 class="summary" id="summary">{UI[variant]["summary"]}</h2>', render(book.summaries[variant], src, out)]
    for s in book.sections[variant]:
        rows = [(n, s["latin"][n], inline(tr, src, out)) for n, tr in s["verses"].items()]
        parts += [
            f'<h2 id="s{s["first"]}">{inline(s["heading"], src, out)}'
            + section_link(f'{other}#s{s["first"]}', UI[variant]["to_reading"]) + "</h2>",
            verse_table(rows, variant),
            render(s["body"], src, out),
        ]
    parts += [f'<h2 id="names">{UI[variant]["names"]}</h2>', render_names(book, variant)]
    return "\n".join(parts)


def render_reading(book: Book, lang: str) -> str:
    """The reading of a book section by section: each group of verses as
    a table of the Latin with the translation of the commentary, then the
    reading of it."""
    out = book.outs(lang + "-reading")
    other = os.path.basename(book.outs(lang))
    parts = []
    for s, c in zip(book.readings[lang], book.sections[lang]):
        src = READING_DIR / lang / f"{book.number:02d}" / f"{s['first']:04d}.md"
        csrc = COMMENTARY_DIR / lang / f"{book.number:02d}" / f"{c['first']:04d}.md"
        parts.append(
            f'<h2 id="s{s["first"]}">{inline(s["heading"], src, out)}'
            + section_link(f'{other}#s{s["first"]}', UI[lang]["to_commentary"]) + "</h2>"
        )
        for g in s["groups"]:
            parts += [
                '<div class="reading-group">',
                verse_table([(n, latin, inline(c["verses"][n], csrc, out)) for n, latin in g["verses"]], lang),
                render(g["body"], src, out),
                "</div>",
            ]
    return "\n".join(parts)


# --- proper names -------------------------------------------------------


# The proper names of each book, a table per book (`## Book N`, `## 第N巻`)
# in each language, shown at the end of the book's commentary; and all of
# them, a row per person, place or word, on a page of their own.
PROPER_NOUN_MD = {lang: COMMENTARY_DIR / lang / "PROPER_NOUN.md" for lang in ("en", "ja")}
PROPER_NOUN_TSV = COMMENTARY_DIR / "PROPER_NOUN.tsv"
NAME_BOOK_RE = re.compile(r"^## (?:Book |第)(\d+)巻?$")
# A location in the table of a book: a verse, a section of the commentary
# (by its verses) or the summary.
NAME_LOCATION_RE = {
    "en": re.compile(r"v\. (?P<verse>\d+)|commentary (?P<section>\d+)(?:–\d+)?|summary(?: \([^)]*\))?"),
    "ja": re.compile(r"(?P<section>\d+)(?:–\d+)?行解説|(?P<verse>\d+)行|要約(?:（[^）]*）)?"),
}


def names_out(lang: str) -> str:
    """The page of all the proper names, in English or Japanese."""
    return f"ilias/names{'-ja' if lang == 'ja' else ''}.html"


def name_id(head: str, used: set[str]) -> str:
    """The anchor of a name, from its Latin form (or its English form where
    it has none) without the macrons, numbered where the same name is
    another person."""
    bare = "".join(c for c in unicodedata.normalize("NFD", head) if not unicodedata.combining(c))
    base = re.sub(r"[^a-z0-9]+", "-", bare.casefold()).strip("-")
    assert base, head
    name, n = base, 1
    while name in used:
        n += 1
        name = f"{base}-{n}"
    used.add(name)
    return name


def name_head(la: str, en: str) -> str:
    return en if la == "—" else la


def load_names(books: list[Book]) -> None:
    """The table of each book in each language, with an anchor for each row
    shared by both languages (#n-achilles)."""
    by_number = {b.number: b for b in books}
    for lang, path in PROPER_NOUN_MD.items():
        book = None
        for line in path.read_text().splitlines():
            if m := NAME_BOOK_RE.match(line):
                book = by_number[int(m.group(1))]
                book.names[lang] = {"head": None, "rows": []}
            elif book and line.startswith("| ") and not line.startswith("|---"):
                cells = split_row(line)
                if book.names[lang]["head"] is None:
                    book.names[lang]["head"] = cells
                else:
                    book.names[lang]["rows"].append(cells)
    for book in books:
        en, ja = (book.names[lang]["rows"] for lang in ("en", "ja"))
        assert [r[:2] for r in en] == [r[:2] for r in ja], book.number
        used: set[str] = set()
        book.name_ids = ["n-" + name_id(name_head(r[0], r[1]), used) for r in en]


def render_names(book: Book, lang: str) -> str:
    """The table of the proper names of a book, each location linked to
    the verse, the section or the summary on the same page."""
    src, out = PROPER_NOUN_MD[lang], book.outs(lang)
    verses = {n for n, _ in book.verses}
    sections = {s["first"] for s in book.sections[lang]}
    table = book.names[lang]

    def location(loc: str) -> str:
        m = NAME_LOCATION_RE[lang].fullmatch(loc)
        assert m, (book.number, loc)
        if m.group("verse"):
            assert int(m.group("verse")) in verses, (book.number, loc)
            href = f"#v{m.group('verse')}"
        elif m.group("section"):
            assert int(m.group("section")) in sections, (book.number, loc)
            href = f"#s{m.group('section')}"
        else:
            href = "#summary"
        # "commentary 1–8" is shortened to "c. 1–8", like "v. 5".
        label = re.sub(r"^commentary ", "c. ", loc)
        return f'<a href="{href}">{html.escape(label)}</a>'

    classes = ["la", "en", "ja", "desc", "loc"] if lang == "ja" else ["la", "en", "desc", "loc"]
    out_html = ['<table class="names">', "<thead><tr>"]
    out_html += [f'<th class="col-{c}">{inline(h, src, out)}</th>' for c, h in zip(classes, table["head"])]
    out_html += ["</tr></thead>", "<tbody>"]
    names = os.path.basename(names_out(lang))
    for id_, link, cells in zip(book.name_ids, book.name_links, table["rows"]):
        tds = [f'<td class="col-{c}">{inline(x, src, out)}</td>' for c, x in zip(classes[:-1], cells[:-1])]
        # The Latin, or the English where there is none, links to the row
        # among all the names.
        i = 0 if cells[0] != "—" else 1
        tds[i] = f'<td class="col-{classes[i]}"><a href="{names}#{link}">{inline(cells[i], src, out)}</a></td>'
        tds.append(f'<td class="col-loc">{", ".join(location(l) for l in cells[-1].split(", "))}</td>')
        out_html.append(f'<tr id="{id_}">' + "".join(tds) + "</tr>")
    out_html += ["</tbody>", "</table>"]
    return "\n".join(out_html)


def load_all_names(books: list[Book]) -> list[dict]:
    """The rows of commentary/PROPER_NOUN.tsv, each with its anchor and,
    for each book it is found in, the anchor of its row in that book's
    table: the row of the same name, of the same English where the book
    has more than one."""
    lines = PROPER_NOUN_TSV.read_text().splitlines()
    assert lines[0] == "la\ten\ten-desc\tja\tja-desc\trefs", lines[0]
    by_number = {b.number: b for b in books}
    used: set[str] = set()
    rows = []
    for line in lines[1:]:
        la, en, en_desc, ja, ja_desc, refs = line.split("\t")
        head = name_head(la, en)
        found = []
        for n in map(int, refs.split(",")):
            book = by_number[n]
            cands = [
                (r[1], id_)
                for r, id_ in zip(book.names["en"]["rows"], book.name_ids)
                if name_head(r[0], r[1]) == head
            ]
            assert cands, (head, n)
            same = [id_ for e, id_ in cands if e == en]
            found.append((book, same[0] if same else cands[0][1]))
        rows.append({
            "id": name_id(head, used), "la": la, "en": en, "ja": ja,
            "desc": {"en": en_desc, "ja": ja_desc}, "refs": found,
        })
    ids = {r["id"] for r in rows}
    for r in rows:
        for d in r["desc"].values():
            for target in re.findall(r"\]\(#([^)]*)\)", d):
                assert target in ids, (r["id"], target)
    # Each row of a book links back to its row among all the names: the
    # row of the same name found in that book, of the same English where
    # there is more than one.
    for book in books:
        book.name_links = []
        for la, en, *_ in book.names["en"]["rows"]:
            head = name_head(la, en)
            cands = [
                r for r in rows
                if name_head(r["la"], r["en"]) == head and any(b is book for b, _ in r["refs"])
            ]
            assert cands, (book.number, head)
            same = [r for r in cands if r["en"] == en]
            book.name_links.append((same or cands)[0]["id"])
    return rows


# --- links --------------------------------------------------------------


# The variant of a page from its name: "" the transcription (or a page of
# the English site), "en" or "ja" a translation (or a page of the Japanese
# site).
VARIANT_RE = re.compile(r"-(en|ja)(?:-reading)?\.html$")


def variant_of(out: str) -> str:
    m = VARIANT_RE.search(out)
    return m.group(1) if m else ""


def site_target(repo_path: str, variant: str = "") -> str | None:
    """The page on the site that publishes a repository file, if any.  From
    a page of a variant, a section file leads to the same variant and an
    edition to its Japanese page if the variant is
    Japanese; a translation leads to its own page."""
    if repo_path == "texts/OVERVIEW.md":
        return overview_out("")  # the translations cite it as the Latin
    m = re.fullmatch(r"translations/(en|ja)/OVERVIEW\.md", repo_path)
    if m:
        return overview_out(m.group(1))
    m = re.fullmatch(r"texts/([^/]+)/(?:README\.md)?", repo_path)
    if m and m.group(1) in EDITIONS:
        return f"texts/{slug(m.group(1))}/index{'-ja' if variant == 'ja' else ''}.html"
    m = re.fullmatch(r"(?:texts|translations/(en|ja))/([^/]+)/(\d{3}-[^/]+)\.md", repo_path)
    if m and m.group(2) in EDITIONS:
        v = m.group(1) or variant
        return f"texts/{slug(m.group(2))}/{m.group(3)}{'-' + v if v else ''}.html"
    return None


def rewrite_href(href: str, src: Path, out: str, github: bool) -> str | None:
    """The link on the site for a link in the Markdown.  A file of the
    repository that is not published is linked on GitHub where `github` is
    set (the landing page), and otherwise not at all (None)."""
    if re.match(r"^[a-z]+:", href) or href.startswith("#"):
        return href
    path, _, frag = href.partition("#")
    repo_path = os.path.relpath(os.path.normpath(src.parent / path), ROOT)
    if path.endswith("/"):
        repo_path += "/"
    target = site_target(repo_path, variant_of(out))
    if target is None:
        if not github:
            return None
        kind = "tree" if (ROOT / repo_path).is_dir() else "blob"
        return f"{REPO_URL}/{kind}/main/{repo_path.rstrip('/')}" + ("#" + frag if frag else "")
    url = os.path.relpath(target, os.path.dirname(out) or ".")
    return url + ("#" + frag if frag else "")


class SiteTreeprocessor(Treeprocessor):
    def __init__(self, md_instance, src: Path, out: str, github: bool):
        super().__init__(md_instance)
        self.src = src
        self.out = out
        self.github = github

    def run(self, root: etree.Element) -> None:
        for a in root.iter("a"):
            href = a.get("href")
            if href:
                new = rewrite_href(href, self.src, self.out, self.github)
                if new is None:
                    a.tag = "span"
                    del a.attrib["href"]
                else:
                    a.set("href", new)
        # The numbered sections of the overview have the same anchors in
        # every variant (#s1).
        for h2 in root.iter("h2"):
            m = re.match(r"(\d+)\. ", h2.text or "")
            if m:
                h2.set("id", f"s{m.group(1)}")
        seen: set[str] = set()
        permalink = UI["ja" if variant_of(self.out) == "ja" else "en"]["permalink"]
        for table in root.iter("table"):
            heads = [(th.text or "").strip() for th in table.iter("th")]
            classes = ["col-" + re.sub(r"\W+", "-", h.lower()).strip("-") for h in heads]
            for row in table.iter("tr"):
                for cell, cls in zip(list(row), classes):
                    cell.set("class", cls)
            if "Verse" not in heads:
                continue
            col = heads.index("Verse")
            table.set("class", "verses translated" if "Translation" in heads else "verses")
            tbody = table.find("tbody")
            for row in tbody if tbody is not None else []:
                verse = "".join(row[col].itertext()) if len(row) > col else ""
                verse = re.sub(r"[^0-9a-z]", "", verse.lower())
                if verse and verse not in seen:
                    seen.add(verse)
                    row.set("id", f"v{verse}")
                    # The number is the permalink of its verse.
                    cell = row[col]
                    a = etree.Element("a", {"href": f"#v{verse}", "title": permalink})
                    a.text, cell.text = cell.text, None
                    for child in list(cell):
                        cell.remove(child)
                        a.append(child)
                    cell.append(a)
            # The verse tables of the editions (verse_tables) have no head,
            # except Vollmer's, which keeps an empty one with only "Homer"
            # over the lines of the Iliad in his margin.
            thead = table.find("thead")
            if self.out.startswith("texts/") and "Text" in heads and thead is not None:
                if "Homer" in heads:
                    for th in thead.iter("th"):
                        if (th.text or "").strip() != "Homer":
                            th.text = None
                else:
                    table.remove(thead)


class SiteExtension(Extension):
    def __init__(self, src: Path, out: str, github: bool):
        super().__init__()
        self.src = src
        self.out = out
        self.github = github

    def extendMarkdown(self, md_instance):
        md_instance.treeprocessors.register(
            SiteTreeprocessor(md_instance, self.src, self.out, self.github), "site", 0
        )


def render(text: str, src: Path, out: str, github: bool = False) -> str:
    return md.markdown(
        text,
        extensions=["tables", "sane_lists", SiteExtension(src, out, github)],
        output_format="html",
    )


# --- sources ------------------------------------------------------------


def keep_verse_lines(body: str) -> str:
    """Give the blocks of quoted verse a line break at each line."""
    blocks = re.split(r"(\n\s*\n)", body)
    for i, block in enumerate(blocks):
        lines = block.strip("\n").split("\n")
        if len(lines) < 2 or lines[0].lstrip().startswith(("|", "-", "<", "#")):
            continue
        if max(len(line) for line in lines[:-1]) <= VERSE_LINE_MAX:
            blocks[i] = "<br>\n".join(lines)
    return "".join(blocks)


def split_row(line: str) -> list[str]:
    """The cells of a Markdown table row (a `\\|` is not a separator)."""
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]


# Own numbers that neither the counted columns nor the printed numbers give:
# Plessis prints The Latin Library's 874 before 873 and numbers them in his
# order, as his index shows (see texts/4-plessis/README.md, INDEX.tsv).
# Keyed by the source's Verse; a row with a printed number keeps it.
OWN_NUMBER_FIXES = {"4-plessis": {"874": "873", "873": "874"}}
# Book numbers added where the book prints none, as an exception: Baehrens
# numbers the books from II, and book I is shown at the first verse.
BOOK_ADDITIONS = {"3-baehrens": {"1": "I"}}


def verse_tables(body: str, edition: str) -> str:
    """Rewrite the verse tables for reading: the Verse column of the source
    (the numbering of The Latin Library, added in the repository) gives way
    to the edition's own number of every verse, which also replaces the
    Printed column; a number printed in the book (every fifth verse, as
    printed, e.g. "[109]", "[245 bis]") is in bold.  The own number is the
    counted Wernsdorf or Baehrens column, and for Plessis and Vollmer, who
    number as The Latin Library, the printed number or else the source's
    Verse.  The margins come before it: Book (Baehrens) and Homer
    (Vollmer's Margin, the lines of the *Iliad*).  The Translation column
    of a translated text follows the Text."""
    out: list[str] = []
    heads: list[str] | None = None
    for line in body.split("\n"):
        if line.startswith("| Verse |"):
            heads = split_row(line)
            cols = (["Book"] if "Book" in heads else []) + (["Homer"] if "Margin" in heads else [])
            cols += ["Verse", "Text"] + (["Translation"] if "Translation" in heads else [])
            out.append("| " + " | ".join(cols) + " |")
            continue
        if heads is None or not line.startswith("|"):
            heads = None
            out.append(line)
            continue
        if line.startswith("|---"):
            out.append("|" + "---|" * len(cols))
            continue
        c = dict(zip(heads, split_row(line)))
        printed = c.get("Printed", "")
        if "Wernsdorf" in c:
            own = c["Wernsdorf"]
        elif "Baehrens" in c:
            own = c["Baehrens"]
        else:
            own = printed or OWN_NUMBER_FIXES.get(edition, {}).get(c["Verse"], c["Verse"])
        own = "" if own == "—" else own
        book = c.get("Book") or BOOK_ADDITIONS.get(edition, {}).get(c["Verse"], "")
        cells = [book] if "Book" in heads else []
        cells += [c["Margin"]] if "Margin" in heads else []
        cells += [f"**{own}**" if printed and own else own, c["Text"]]
        cells += [c["Translation"]] if "Translation" in heads else []
        out.append("| " + " | ".join(cells) + " |")
    return "\n".join(out)


TITLE_RE = re.compile(r"^Title: (.*)$", re.M)
TRANSCRIBER_RE = re.compile(
    r"^((?:List of manuscripts \(not in the text layer|Stemma \(a diagram, described here\)"
    r"|写本一覧（テキスト層にはなく|系統図（原著の図を文で記述）).*?)(?:\n\n|\n*\Z)",
    re.M | re.S,
)
LL_LABEL_RE = re.compile(r" \(LL (?:\d+|—)\)")


def sic(printed: str, fixed: str, lang: str) -> str:
    """The corrected form shaded, with the printed form in its title, or
    a fixed message when the book omits it."""
    ui = UI[lang]
    title = ui["sic_title"].format(printed=printed) if printed else ui["sic_added"]
    return f'<span class="sic" title="{html.escape(title)}">{fixed}</span>'


# An item continued from the previous page.  The translations put such an
# item whole on its first page, so only the transcriptions have them.
CONT_ITEM_RE = re.compile(r"- (\*\*|)\(cont\.\)\1 ")


def join_continued(body: str) -> str:
    """Join an item continued from the previous page to the last item of
    that page, removing a hyphen that breaks a word across them.  The
    joined text is then before the mark of its page."""
    lines = body.split("\n")
    out: list[str] = []
    seen_page = False
    for line in lines:
        m = CONT_ITEM_RE.match(line)
        if m and seen_page:
            rest = line[m.end():]
            k = next((k for k in range(len(out) - 1, -1, -1) if out[k].startswith("- ")), None)
            mark = next((j for j in range(len(out) - 1, -1, -1) if PAGE_RE.match(out[j])), None)
            if k is not None and mark is not None and k < mark:
                prev = out[k]
                if re.search(r"[^\W\d_]-$", prev) and re.match(r"[a-z]", rest):
                    out[k] = prev[:-1] + rest
                else:
                    out[k] = f"{prev} {rest}"
                continue
        if PAGE_RE.match(line):
            seen_page = True
        out.append(line)
    return "\n".join(out)


def preprocess(body: str, pages: list[dict], edition: str, lang: str = "en") -> str:
    body = join_continued(body)
    body = verse_tables(body, edition)
    # Other additions of the repository: Lemaire's "(LL n)" is dropped;
    # the title of Lemaire's text and the notes of the transcriber are set
    # apart from the text of the book.
    body = LL_LABEL_RE.sub("", body)
    body = TITLE_RE.sub(
        lambda m: '<div class="book-title">' + m.group(1).replace(" / ", "<br>") + "</div>", body
    )
    body = TRANSCRIBER_RE.sub(
        lambda m: '<div class="transcriber-note">' + " ".join(m.group(1).split()) + "</div>\n\n",
        body,
    )
    body = body.replace("\\<", "&lt;")
    body = SIC_RE.sub(lambda m: sic(m.group(1), m.group(2), lang), body)

    def page_mark(m: re.Match) -> str:
        label, pdf = m.group(1), m.group(2)
        pid = page_id(label)
        pages.append({"label": label, "id": pid, "pdf": pdf})
        return f'<div class="page-mark" id="{pid}"><a href="#{pid}">p. {label}</a></div>'

    body = PAGE_RE.sub(page_mark, body)
    return keep_verse_lines(body)


def split_header(text: str) -> tuple[str, str, str]:
    """Split a section file into its title, header paragraph and body."""
    lines = text.split("\n")
    assert lines[0].startswith("# "), lines[0]
    title = lines[0][2:].strip()
    rest = "\n".join(lines[1:]).lstrip("\n")
    header, _, body = rest.partition("\n\n")
    header = GENERATED_RE.sub("", header)
    header = TRANSLATION_NOTE_RE.sub("", header).strip()
    # In some translations the note follows the bibliographic paragraph.
    m = TRANSLATION_NOTE_RE.match(body)
    if m:
        body = body[m.end():].lstrip("\n")
    return title, header, body


# The opening note of a translation, which names its original in the
# repository: "English translation of [...](...); see [...](...)." or
# "[...](...) の日本語訳。[...](...) を参照。"
TRANSLATION_NOTE_RE = re.compile(
    r"English translation of [^\[]*?\[[^\]]*\]\([^)]*\);\s+see\s+\[[^\]]*\]\([^)]*\)\.?"
    r"|\[[^\]]*\]\([^)]*\) の[^。\[]*日本語訳。\[[^\]]*\]\([^)]*\) を参照。"
)


def table_rows(text: str) -> list[list[str]]:
    rows = []
    for line in text.splitlines():
        if line.startswith("|") and not line.startswith("|---"):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows[1:]  # without the header row


def load_edition(key: str) -> Edition:
    readme = (TEXTS_DIR / key / "README.md").read_text()
    name = readme.splitlines()[0].lstrip("# ").strip()
    files = []
    for row in table_rows((TEXTS_DIR / key / "INDEX.md").read_text()):
        m = TABLE_LINK_RE.fullmatch(row[0])
        stem = m.group(1).removesuffix(".md")
        tf = TextFile(key, stem, row[1], row[3])
        heading = (TRANSLATIONS_DIR / "ja" / key / f"{stem}.md").read_text().split("\n", 1)[0]
        tf.sections = {"en": row[1], "ja": heading.split(": ", 1)[1].strip()}
        files.append(tf)
    ja_readme = (TRANSLATIONS_DIR / "ja" / "README.md").read_text()
    ja_name = re.search(rf"\[([^\]]+)\]\(\.\./\.\./texts/{key}/README\.md\)", ja_readme).group(1)
    return Edition(key, name, files, {"en": name, "ja": ja_name})


def edition_intro_ja(key: str) -> str:
    """The Japanese of edition_intro, from translations/ja/EDITION/README.md:
    its bibliographic section without its heading, then the overview with
    its heading, as in the English README."""
    text = (TRANSLATIONS_DIR / "ja" / key / "README.md").read_text()
    sections = text.split("\n## ")[1:]
    bib = sections[0].split("\n", 1)[1].strip()
    return "\n\n".join([bib] + ["## " + s.strip() for s in sections[1:]])


def landing_ja() -> list[tuple[str, str | None, str]]:
    """The sections of translations/ja/README.md, the text of the Japanese
    landing page, as (heading, link of the heading, Markdown); a heading
    may be a link (`## [概説](OVERVIEW.md)`)."""
    text = (TRANSLATIONS_DIR / "ja" / "README.md").read_text()
    sections = []
    for s in text.split("\n## ")[1:]:
        heading, body = (part.strip() for part in s.split("\n", 1))
        m = TABLE_LINK_RE.fullmatch(heading)
        if heading == "校訂版":
            body = newest_first(body)
        sections.append((m.group(1), m.group(2), body) if m else (heading, None, body))
    return sections


def edition_intro(key: str) -> str:
    """The README of an edition up to its Files section, without the heading."""
    readme = (TEXTS_DIR / key / "README.md").read_text()
    body = readme.split("\n", 1)[1]
    return ITEM_NOTE_RE.sub("", body.split("\n## Files\n", 1)[0])


# Rows of src/INDEX.md that belong to the scan rather than to the book.
SCAN_ROW_RE = re.compile(r"^(Blank|Section half-title)|title page", re.I)
# Remarks on the scan within a row: a parenthesis or a part of one.
SCAN_NOTE_RE = re.compile(r"PDF|scan|blank|text layer|ends at item", re.I)


def inline(text: str, src: Path, out: str) -> str:
    html = render(text, src, out)
    return html.removeprefix("<p>").removesuffix("</p>")


def clean_section(cell: str) -> str:
    """A row of src/INDEX.md as an entry of a book's contents: without the
    bold that marks the published rows and the remarks on the scan."""
    cell = cell.replace("**", "")
    cell = re.sub(r";\s*blank verso \(\d+\)", "", cell)

    def paren(m: re.Match) -> str:
        parts = [s for s in m.group(1).split(";") if not SCAN_NOTE_RE.search(s)]
        return f" ({';'.join(parts).strip()})" if parts else ""

    return re.sub(r"\s*\(([^()]*(?:\([^()]*\)[^()]*)*)\)", paren, cell).strip()


def first_page(cell: str) -> str:
    """The first printed page of a range, as in a book's contents."""
    return re.split(r"[–-]", cell.replace("*", ""))[0].strip().strip("[]")


def edition_contents(key: str, out: str) -> dict:
    """The contents of the volume of an edition, like those of a book, from
    its section in src/INDEX.md: the volume (the heading of the section),
    its title, the number of pages of the scan, and the parts of the
    volume, each a list of entries with their first printed page.  The rows
    of the scan (leaves without a printed page, blank pages, title pages)
    and the remarks on it are left out; an entry published on the site
    links to its page at its first printed page."""
    number = key.split("-", 1)[0]
    section = next(
        s for s in re.split(r"\n---\n", INDEX_MD.read_text())
        if s.lstrip().startswith(f"## {number}. ")
    ).strip()
    heading, _, body = section.partition("\n")
    head, _, parts = body.partition("\n### ")
    bullets = re.split(r"\n(?=- \*\*)", head.strip())
    title = next(b for b in bullets if b.startswith("- **Title**"))
    title = re.sub(r"^- \*\*Title\*\*: ", "", title).replace("**", "")
    title = re.sub(r"\n  (?=\s*- )", "\n", title)  # sub-bullets to a list
    title = re.sub(r":\n- ", ":\n\n- ", title, count=1)
    scan = next(b for b in bullets if b.startswith("- **Scan**"))
    groups = []
    for block in ("### " + parts).split("\n### "):
        lines = block.removeprefix("### ").splitlines()
        group = {"heading": inline(lines[0], INDEX_MD, out), "entries": []}
        for line in lines[1:]:
            if not line.startswith("|") or line.startswith("|---") or "Printed Pages" in line:
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            pages, section_cell, published = cells[0], cells[2], cells[3]
            if pages == "—" or SCAN_ROW_RE.search(section_cell.replace("*", "")):
                continue
            entry = clean_section(section_cell).replace("\\<", "&lt;")
            page = first_page(pages)
            # A half-title of a part, which repeats the heading of the part,
            # is left out of a row that lists the pages after it.
            m = re.fullmatch(r"Half-title: .*?; (.*) \((.*?),? ?p\. (\S+)\)", entry)
            if m:
                entry = f"{m.group(1)} ({m.group(2)})" if m.group(2) else m.group(1)
                page = m.group(3)
            link = TABLE_LINK_RE.search(published)
            if link:
                entry = f"[{entry}]({link.group(2)}#{page_id(page)})"
            group["entries"].append({"title": inline(entry, INDEX_MD, out), "page": page})
        groups.append(group)
    return {
        "volume": inline(heading.split(" — ", 1)[1], INDEX_MD, out),
        "title": render(title, INDEX_MD, out),
        "total": int(re.search(r"\((\d+) PDF pages\)", scan).group(1)),
        "groups": groups,
    }


def newest_first(md: str) -> str:
    """The list of editions in md, whose items are in the order of the
    numbers of their directories, the oldest first, turned round so that
    the site lists them newest first, as in the sidebar; the text around
    the list stays as it is."""
    lines = md.split("\n")
    start = next(i for i, line in enumerate(lines) if line.startswith("- "))
    end = start
    while end < len(lines) and (lines[end].startswith(("- ", "  ")) and lines[end].strip()):
        end += 1
    items: list[list[str]] = []
    for line in lines[start:end]:
        if line.startswith("- "):
            items.append([])
        items[-1].append(line)
    assert len(items) == len(EDITIONS), items
    return "\n".join(lines[:start] + [l for item in reversed(items) for l in item] + lines[end:])


# The works of the References of the root README cited on the landing
# page, by the beginning of their entries.
LANDING_REFERENCES = ['- "[Ilias Latina]', "- Bébio Itálico,", "- D. B. Monro and T. W. Allen"]


def landing_intro() -> tuple[str, str, str, str]:
    """'About the poem' of the root README, the list of editions at the
    top of texts/README.md with the introduction of the overview after
    it, and the entries of the References of the root README in
    LANDING_REFERENCES."""
    root = (ROOT / "README.md").read_text()
    about = re.search(r"\n## About the poem\n(.*?)\n## ", root, re.S).group(1)
    refs = re.search(r"\n## References\n(.*?)\n### ", root, re.S).group(1)
    entries = re.split(r"\n(?=- )", refs.strip())
    refs = "\n".join(e for e in entries if e.startswith(tuple(LANDING_REFERENCES)))
    assert refs.count("\n- ") == len(LANDING_REFERENCES) - 1, refs
    # Links to the sections of the README lead to it on GitHub.
    refs = refs.replace("](#", "](README.md#")
    texts = (TEXTS_DIR / "README.md").read_text().split("\n", 1)[1]
    editions = texts.split("\n\nThe texts of the editions", 1)[0]
    editions, overview = editions.split("\n\n[OVERVIEW.md](OVERVIEW.md)", 1)
    overview = "[OVERVIEW.md](OVERVIEW.md)" + overview
    editions = ITEM_NOTE_RE.sub("", editions)
    editions = EDITION_LINK_RE.sub(
        lambda m: f"[{load_edition(m.group(1)).name}](", editions
    )
    # The link that names the file is the subject of the paragraph; on the
    # site the heading links to the essay, and the paragraph describes it.
    overview = overview.replace(
        "[OVERVIEW.md](OVERVIEW.md) gathers what the four editors thought of the\npoem into one essay in Latin",
        "What the four editors thought of the poem, gathered into one essay in\nLatin",
        1,
    )
    assert "[OVERVIEW.md]" not in overview, overview
    return about.strip(), overview.strip(), newest_first(editions.strip()), refs


# --- build --------------------------------------------------------------


def main() -> None:
    env = Environment(
        loader=FileSystemLoader(TEMPLATES_DIR),
        autoescape=select_autoescape(["html"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    editions = [load_edition(key) for key in EDITIONS]
    books = load_books()
    load_names(books)
    all_names = load_all_names(books)

    if DIST_DIR.exists():
        shutil.rmtree(DIST_DIR)
    (DIST_DIR / "assets").mkdir(parents=True)
    for f in STATIC_DIR.iterdir():
        shutil.copy(f, DIST_DIR / "assets" / f.name)

    # Render the text pages first: their page lists go into the sidebar.
    rendered: dict[str, tuple[str, str]] = {}
    for ed in editions:
        for tf in ed.files:
            for variant in VARIANTS:
                src, out = tf.srcs(variant), tf.outs(variant)
                title, header, body = split_header(src.read_text())
                if not variant:
                    tf.title = title
                tf.pages[variant] = []
                body = preprocess(body, tf.pages[variant], ed.key, variant or "en")
                rendered[out] = (render(header, src, out), render(body, src, out))

    # The overview: its title, its sections for the sidebar and its body.
    overview = {"outs": {v: overview_out(v) for v in VARIANTS}, "titles": {}, "sections": {}}
    for variant, src in OVERVIEW_SRCS.items():
        out = overview_out(variant)
        title, body = src.read_text().split("\n", 1)
        body = OVERVIEW_NOTE_RE.sub("", body.lstrip("\n"), count=1)
        overview["titles"][variant] = inline(title.removeprefix("# "), src, out)
        overview["sections"][variant] = [
            {"id": f"s{m.group(1)}", "label": inline(m.group(2), src, out)}
            for m in OVERVIEW_SECTION_RE.finditer(body)
        ]
        rendered[out] = ("", render(body, src, out))

    def write(out: str, template: str, **ctx) -> None:
        base = os.path.relpath(".", os.path.dirname(out) or ".")
        base = "" if base == "." else base + "/"
        lang = ctx.pop("lang", "en")
        ctx.setdefault("variant", "ja" if lang == "ja" else "")
        html = env.get_template(template).render(
            base=base, editions=editions[::-1], books=books, poem_out=poem_out, names_out=names_out, overview=overview, lang=lang, ui=UI[lang], site_title=UI[lang]["site_title"],
            repo_url=REPO_URL, **ctx
        )
        path = DIST_DIR / out
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html)

    # The landing page in each language, linked to each other.
    alternates = [
        {"lang": "en", "href": "index.html", "label": "English"},
        {"lang": "ja", "href": "index-ja.html", "label": "日本語"},
    ]
    about, overview_md, editions_md, refs_md = landing_intro()
    write(
        "index.html",
        "index.html",
        alternates=alternates,
        # (heading, link of the heading, HTML)
        sections=[
            ("", None, render(about, ROOT / "README.md", "index.html", github=True)),
            ("Overview", overview_out(""), render(overview_md, TEXTS_DIR / "README.md", "index.html", github=True)),
            ("The editions", None, render(editions_md, TEXTS_DIR / "README.md", "index.html", github=True)),
            ("References", None, render(refs_md, ROOT / "README.md", "index.html", github=True)),
        ],
    )
    src = TRANSLATIONS_DIR / "ja" / "README.md"
    sections = landing_ja()
    write(
        "index-ja.html",
        "index.html",
        lang="ja",
        alternates=alternates,
        sections=[
            (
                "" if i == 0 else heading,
                href and rewrite_href(href, src, "index-ja.html", github=False),
                render(text, src, "index-ja.html", github=True),
            )
            for i, (heading, href, text) in enumerate(sections)
        ],
    )

    # The contents of the poem in each language, linked to each other.
    for lang in ("en", "ja"):
        write(
            poem_out(lang),
            "poem.html",
            lang=lang,
            alternates=[{"lang": l, "href": poem_out(l)} for l in ("en", "ja")],
            current_poem=True,
        )

    # All the proper names in each language, linked to each other.
    for lang in ("en", "ja"):
        out = names_out(lang)
        write(
            out,
            "names.html",
            lang=lang,
            alternates=[{"lang": l, "href": names_out(l)} for l in ("en", "ja")],
            names=[
                dict(r, desc=inline(r["desc"][lang], PROPER_NOUN_TSV, out),
                     refs=[(b.number, f"{os.path.basename(b.outs(lang))}#{id_}") for b, id_ in r["refs"]])
                for r in all_names
            ],
            current_names=True,
        )

    # The poem, book by book: the Latin and its translations with
    # commentary, linked like the variants of a section file.
    for i, book in enumerate(books):
        for pv in POEM_VARIANTS:
            variant = pv.removesuffix("-reading")
            reading = pv != variant
            lang = "ja" if variant == "ja" else "en"
            note = UI[lang]["reading_note" if reading else "commentary_note"]
            write(
                book.outs(pv),
                "ilias.html",
                lang=lang,
                variant=variant,
                poem_variant=pv,
                variants=POEM_VARIANTS,
                alternates=[
                    {"lang": v.removesuffix("-reading") or "la", "href": book.outs(v)}
                    for v in POEM_VARIANTS
                    if v.endswith("-reading") == reading
                ],
                book=book,
                body=render_book(book, pv),
                note=note.format(url=READING_README if reading else COMMENTARY_README),
                prev=books[i - 1] if i > 0 else None,
                next=books[i + 1] if i + 1 < len(books) else None,
                current_book=book.number,
            )

    # The overview in Latin and its translations, like a section file.
    for variant in VARIANTS:
        write(
            overview_out(variant),
            "overview.html",
            lang="ja" if variant == "ja" else "en",
            variant=variant,
            variants=VARIANTS,
            alternates=[{"lang": v or "la", "href": overview_out(v)} for v in VARIANTS],
            body=rendered[overview_out(variant)][1],
            current_overview=True,
        )

    for ed in editions:
        src = TEXTS_DIR / ed.key / "README.md"
        src_ja = TRANSLATIONS_DIR / "ja" / ed.key / "README.md"
        ed_alternates = [
            {"lang": "en", "href": ed.out, "label": "English"},
            {"lang": "ja", "href": ed.out_ja, "label": "日本語"},
        ]
        write(
            ed.out,
            "edition.html",
            alternates=ed_alternates,
            edition=ed,
            intro=render(edition_intro(ed.key), src, ed.out),
            contents=edition_contents(ed.key, ed.out),
            current_edition=ed.key,
        )
        # The Japanese page: the overview from its Japanese text, and the
        # same contents (titles in Latin and English) under Japanese words.
        write(
            ed.out_ja,
            "edition.html",
            lang="ja",
            alternates=ed_alternates,
            edition=ed,
            intro=render(edition_intro_ja(ed.key), src_ja, ed.out_ja),
            contents=edition_contents(ed.key, ed.out_ja),
            current_edition=ed.key,
        )
        for i, tf in enumerate(ed.files):
            # The transcription and its translations, each a page, linked
            # by the tabs; the alternates name the language of the text.
            alternates = [
                {"lang": "la" if not v else v, "href": tf.outs(v)} for v in VARIANTS
            ]
            for variant in VARIANTS:
                out = tf.outs(variant)
                header, body = rendered[out]
                write(
                    out,
                    "text.html",
                    lang="ja" if variant == "ja" else "en",
                    variant=variant,
                    variants=VARIANTS,
                    alternates=alternates,
                    edition=ed,
                    text=tf,
                    header=header,
                    body=body,
                    prev=ed.files[i - 1] if i > 0 else None,
                    next=ed.files[i + 1] if i + 1 < len(ed.files) else None,
                    current_edition=ed.key,
                    current_file=tf.name,
                )
    print(f"Built {DIST_DIR.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
