# ilias-latina

Texts and tools for writing a commentary on the Latin text of the
*Ilias Latina* (Baebius Italicus, 1st century AD), a 1,070-line Latin
summary of Homer's Iliad.

## About the poem

The *Ilias Latina* retells Homer's *Iliad* in 1,070 Latin hexameters,
against the 15,687 lines of the original in the edition of Monro and
Allen.  Its opening and closing lines form the acrostics ITALICUS and
SCRIPSIT, "Italicus wrote (it)", once two verses are emended, and a
15th-century Vienna manuscript gives the full name, Baebius Italicus.
The poem is generally placed before the death of Nero (AD 68), and of
the Latin translations of Homer it alone survives complete.  It seems
to have been used in schools already in antiquity, and it was read in
them throughout the Middle Ages, known as *Homerus* and later as
*Pindarus Thebanus*.

## Background

Numbers in brackets refer to the [Internet Archive](#internet-archive)
list under References.

### Latin Homer before the *Ilias Latina*

Livius Andronicus' Saturnian *Odyssey* was a school book, but the *Iliad*
had no lasting Latin version.  Cn. Matius and Ninnius Crassus translated
it under the Republic, and in the early Empire Attius Labeo made a
literal hexameter version mocked by Persius, while Polybius, the freedman
of Claudius, produced a work praised by Seneca, possibly in prose.  Of
all these only the *Ilias Latina* survives [5].

### Date

Verses 899–902, which praise the line of Aeneas, point to the
Julio-Claudian dynasty, and the poem is clearly later than Ovid.  It is
generally placed before the death of Nero [3][4][5].

### Author

- The initial letters of verses 1–8 and 1063–1070 read ITALICES and
  SCQIPSIT in the manuscripts; after emendation they give ITALICUS
  SCRIPSIT.  The acrostics were first noticed by F. Bücheler (1880) [3][5].
- Bücheler took the author to be Silius Italicus, author of the *Punica*.
  This is rejected because Martial implies that Silius began writing
  poetry only after retiring from public life, after Nero, and because
  the style differs from the *Punica* [3][4][5].
- The full name comes from the title in a 15th-century Vienna manuscript
  (lat. 3509): *Bebii Italici poetae clarissimi epithome in quatuor
  viginti libros Homeri Iliados*.  Vollmer accepts it as Baebius
  Italicus [6].
- From the Middle Ages to the 18th century the poem went under other
  names: *Homerus*, *Homerus Latinus*, and from the 11th century
  *Pindarus* or *Pindarus Thebanus* (Benzo of Alba, c. 1087; Hugo von
  Trimberg, 13th century; also *Pandarus* in one manuscript) [3][4][5].
  The printed editions kept the name *Pindarus Thebanus* [1].  Wernsdorf
  proposed Avienus, having earlier suggested Pentadius [2].

### Structure

The manuscripts divide the poem into 24 books after the *Iliad*, though
the division does not always agree with Homer.  Vollmer thinks it was
added by a late-antique schoolmaster, not by the poet [6].

The divisions used here are based on the Portuguese translation listed
under [References](#references), which follows Scaffai's edition.  The
first verse of each book was checked against the Latin text of The Latin
Library, and the verse numbers agree with it; only book 15 begins
earlier, at 790 (see below).  Each book is defined by its first verse
and runs up to the verse before the next book.  The first verses and a
summary of each book are listed in
[texts/README.md](texts/README.md).

This repository follows the text and verse order of The Latin Library;
the translation was consulted for the book divisions and is used only as
an aid for checking the content.  Scaffai's edition, as printed in the
translation, differs in three places:

- Verse 791, a gap in The Latin Library text (`<>`), is absent: the
  numbering goes from 790 to 792, and book 15 begins at 792.  Here book
  15 begins at 790 instead, as in the editions of Vollmer, Baehrens,
  Plessis and Wernsdorf: 790 already renders *Iliad* 15 (15.306–307;
  see [commentary/alignment.tsv](commentary/alignment.tsv)).  The gap
  therefore falls in book 15.
  According to Vollmer's apparatus, the verse is *Instaurantque manus,
  cedit Pelopeia uirtus*; it is absent from most manuscripts and stands
  in the text of Munich lat. 5594 and of the edition Vollmer calls X,
  and in the margin of others [6].  Baehrens prints it in square
  brackets [3], Plessis below the text [4], and Wernsdorf in the text
  as his 794 [2].
- Book 16 has a verse 827a that The Latin Library lacks.  Plessis prints
  it in square brackets as 827 bis (*Obicit et saxum magno cum robore
  missum*) [4]; Wernsdorf has it in the text as his 831 (*Objicit et
  saxum multo cum pondere missum*) [2].
- Verse 597 (*alterni librant gladios et uulnera miscent*) is moved after
  601.  In the manuscript order it interrupts the simile of the fighting
  boars (595–600); after 601 it completes the sentence *Tales Priamides
  ardorque Aiacis in armis …* that applies the simile to Hector and Ajax.
  Vollmer also prints the verse after 601 [6]; Plessis prints it below
  the text as a gloss ("nihil hoc nisi glossema est") [4].

The numbering of Vollmer, Baehrens, Plessis and Wernsdorf (Lemaire), as
far as it differs from The Latin Library, is described with their texts
([texts/6-vollmer/](texts/6-vollmer/README.md),
[texts/3-baehrens/](texts/3-baehrens/README.md),
[texts/4-plessis/](texts/4-plessis/README.md),
[texts/2-lemaire/](texts/2-lemaire/README.md)); for example, Baehrens
omits verse 69 and counts a lacuna as 80, Plessis keeps the same
numbers and prints the verses he rejects, such as 69, below the text,
and Wernsdorf counts 1075 verses, with seven that The Latin Library
does not have.
The verses and the book divisions of the four editions are compared in
[texts/concordance.md](texts/concordance.md).

The proportions are very uneven: books 1–5 take 537 verses, just over
half, while book 13 has seven verses and book 17 three [5].

The introduction to the Portuguese translation adds the following:

- The book divisions are not always clear and sometimes fall within a
  verse; the poet also changes the order of some events, especially
  towards the end.
- The poem is a selective rather than a regular summary.  Some episodes,
  such as Chryses' prayer or the duel of Menelaus and Paris, keep nearly
  their Homeric length, while others are left out.  Several episodes are
  merged, so that one character does what several do in Homer.
- Hence the poem was probably not written for schools, although it was
  later used there.

### Style

The poet writes clear, fluent hexameters modelled above all on Vergil and
Ovid [3][4][5].  Butler judges that he knew "his Vergil well and his Ovid
better" [5].

### Transmission and reception

- The poem seems to have been used in schools already in antiquity; a
  trace is found in Lactantius Placidus, the commentator on Statius [3].
- According to Vollmer, a single old copy, perhaps from Spain, reached
  the Carolingian age and was copied for schools from the 9th century on.
  The manuscripts fall into two families.  The oldest witnesses are
  10th–11th-century fragments and manuscripts (Brussels, Valenciennes,
  Antwerp) [6].
- Medieval use: Ermenricus quotes verse 7 in a letter to Grimald
  (850–855); the *Gesta Berengarii* (10th century) borrows many verses;
  Eberhard of Béthune's *Labyrinthus* lists it among school authors [3][5].
- The first printed edition appeared about 1477 [6].  Spondanus printed
  the poem after his Homer (1606) as an *Epitome* by Pindarus Thebanus
  [1].

### History of scholarship

Dutch scholars of the 18th century did much of the early work (P. Bondam,
A. van Dorp, J. Schrader, E. W. Higt, J. van der Dussen 1769, A. de Booy
1771).  Wernsdorf collected it in *Poetae Latini Minores* IV (1784),
reprinted by Lemaire [2]; the edition of Th. van Kooten was completed by
H. Weytingh (Leiden and Amsterdam, 1809, according to Vollmer [6];
Baehrens gives Amsterdam, 1806 [3]).  Critical editions followed from
L. Müller, Baehrens [3], Plessis [4] and Vollmer [6].  Modern editions and
commentaries include Scaffai (1982; 2nd ed. 1997), Kennedy (1998),
Perkins (2006), Falcone & Schubert (2022) and Green (2025).

## Text

[texts/ilias.txt](texts/ilias.txt) is the Latin text of The Latin Library
with a Markdown heading for each of the 24 books (`## 1` to `## 24`) at
the divisions under [Structure](#structure).  The verses keep their
numbers (`N TEXT`) and the editorial signs of the page (`<que>`, `<>`,
`*`).  The books are listed with summaries in
[texts/README.md](texts/README.md).

## Tools

This repository provides helper tools for preparing the commentary from
the Latin text of The Latin Library and the public-domain editions
organized in [texts/](texts/README.md) (Lemaire [2], Baehrens [3],
Plessis [4], Vollmer [6]); the Portuguese translation is used only as an
aid for checking the content (see [References](#references)).  The steps
of the work and their state are described in [PLAN.md](PLAN.md).

The tools require [uv](https://docs.astral.sh/uv/), `make`, `curl` and
poppler-utils.  See [src/README.md](src/README.md) for usage.

[commentary/](commentary/README.md) holds an
[English translation and commentary](commentary/en/README.md), made
section by section from the text of The Latin Library, the notes of the
editions that apply to it and the Greek of the *Iliad*, and a
[Japanese translation](commentary/ja/README.md) made from the English.
Both versions are complete and checked in all 24 books. Their directory
guides describe the files, proper-name tables, review records and the
models responsible for production and proofreading.

[reading/](reading/README.md) holds readings of the Latin in
[Japanese](reading/ja/README.md) and [English](reading/en/README.md):
each section read in the order of the Latin, one word at a time, from
what is already known to what is new, following
[commentary/METHOD.md](commentary/METHOD.md). They are kept section by
section beside the commentary of the same language, so that the two can
be read side by side. Both cover all 24 books; they were drafted by
models, partly in an agent harness ([HARNESS.md](HARNESS.md)), and
corrected by hand.

[macron/](macron/README.md) holds the Latin text of The Latin Library
with its long vowels marked and consonantal u written v (*Dīva* for
*Diua*), for the Latin of the translations and the readings; the Latin
text itself stays as The Latin Library gives it.  The vowels were
marked by Johan Winge's [Latin Macronizer](https://alatius.com/macronizer/),
and its output is checked against the metre and the grammar, with every
correction recorded in [macron/REVIEW.tsv](macron/REVIEW.tsv) and
the names not found in the poem in [macron/LEMMAS.tsv](macron/LEMMAS.tsv).
The Latin of the translations and the readings, and of the tables of
proper names, is in this spelling.

[ocr/](ocr/README.md) holds the transcriptions of the four editions
page by page, restricted to the 440 pages of the *Ilias Latina*, with
independent OCR readings (GLM-OCR and Tesseract) and scripts for
checking the transcriptions against the page scans word by word; the
method is described in [ocr/GUIDE.md](ocr/GUIDE.md).  The page files
are the source of the editions in [texts/](texts/README.md), which are
joined from them by a script and hold only the Latin; their English
and Japanese translations are in [translations/](translations/README.md).

[templates/](templates/README.md) builds a static website for GitHub
Pages, published in stages: at present it gives the transcriptions of
the four editions, each edition with its overview and the contents of
its volume.  `make build` in this directory builds it into `dist/`,
`make serve` shows it locally and `make deploy` publishes it to the
`gh-pages` branch.

## References

- "[Ilias Latina](https://en.wikipedia.org/wiki/Ilias_Latina)", English
  Wikipedia (retrieved 2026-09-25).  The poem first came to our
  attention through this article.
- [*Ilias Latina*](https://www.thelatinlibrary.com/ilias.html), The Latin
  Library.  The Latin text used by the tools and published as
  [texts/ilias.txt](texts/ilias.txt).  The site
  [states](https://www.thelatinlibrary.com/about.html) that it has taken
  every reasonable precaution to ensure its texts are in the public
  domain.
- Bébio Itálico, *A Ilíada Latina*, translated from the Latin, with
  introduction and notes, by Priscilla Adriane Ferreira Almeida.
  Coimbra: Imprensa da Universidade de Coimbra, 2021.
  [doi:10.14195/978-989-26-2205-7](https://doi.org/10.14195/978-989-26-2205-7).
  Portuguese translation, based on the edition of M. Scaffai (1997).
  Consulted for the book divisions under [Structure](#structure) and
  used as an aid for checking the content.  The results of comparing
  it line by line with the text of The Latin Library, with the lines
  concerned quoted, are in [src/PORTUGUESE.md](src/PORTUGUESE.md).
- D. B. Monro and T. W. Allen (eds.), *Homeri Opera*, vols. 1–2 (the
  *Iliad*), 3rd ed.  Oxford: Clarendon Press, 1908–1920.  The Greek
  text of the *Iliad* in the TEI encoding of the
  [Perseus Digital Library](https://github.com/PerseusDL/canonical-greekLit)
  (CC BY-SA 4.0).  Its line numbers are used in
  [commentary/alignment.tsv](commentary/alignment.tsv); the Greek text
  itself is not part of this repository.

### Internet Archive

Public-domain books on archive.org, in order of publication.  The
editions [2], [3], [4] and [6] are the sources of the commentary: they
are organized for reference in [texts/](texts/README.md) and used
throughout.  [1] and [5] are cited only for the background above.
The numbers also prefix the names of the editions and their scans in
the repository (`2-lemaire`, `3-baehrens`, `4-plessis`, `6-vollmer` in
[texts/](texts/README.md), [ocr/](ocr/README.md) and `translations/LANG/`;
`tmp/6-p1poetaelatinimi02baeh.pdf`); [1] and [5] have no directory.

1. Jean de Sponde (Spondanus) (ed.), [*Homeri quae extant omnia*](https://archive.org/details/homeriquextant00home).
   Basel: Henricpetri, 1606.  Homer with Latin translation and
   commentary.
   - The poem is printed after the notes on *Iliad* 24 as *Epitome ac
     summa universae Iliados Homeri, Pindaro Thebano auctore*.
   - Text only, without notes.  Of interest as evidence of the
     Renaissance attribution to Pindarus Thebanus.
   - The OCR is poor: two columns are mixed and the long s is misread.

2. N. E. Lemaire (ed.), [*Poetae Latini Minores*, vol. 3](https://archive.org/details/poetaelatinimin00unkngoog).
   Paris: Lemaire, 1824.  Reprints Wernsdorf's edition (1784) of the poem
   as *Incerti auctoris (vulgo Pindari Thebani) Epitome Iliados Homeri*.
   - The only running commentary among these books: Latin notes on each
     passage with parallels from Vergil, Ovid, Statius, Valerius Flaccus
     and others, and discussion of readings, keyed to Wernsdorf's own
     numbering (1075 verses).  Four excursus discuss difficult passages.
   - A long prooemium (pp. 455–507): Wernsdorf's argument for Avienus
     as the author (giving up his earlier Pentadius, p. 468) and against
     the name Pindarus Thebanus, outdated but useful for the history of
     the question; the earlier Latin translators of Homer with their
     fragments; the manuscripts and editions of the poem.
   - *De Epitome Iliados Homeri ejusque auctore testimonia auctorum ac
     judicia*: ancient and later testimonia and judgements on the poem.

3. Emil Baehrens (ed.), [*Poetae Latini Minores*, vol. 3–4](https://archive.org/details/poetaelatinimino34baeh).
   Leipzig: Teubner, 1881–1882.  Vol. 3 contains the *Ilias Latina*.
   - A short Latin preface on the author, the date and medieval
     reception (Ermenricus, *Gesta Berengarii*, Benzo, Hugo von
     Trimberg, Eberhard of Béthune), on the name Pindarus, on the eight
     manuscripts used (B E F G L M N V) and on the earlier editions.
   - The apparatus is mostly manuscript readings, but notes the verses
     borrowed by the *Gesta Berengarii* and the conjectures of earlier
     editors (Higtius, Schraderus, Kootenus, L. Muellerus and others).
   - Verses held to be interpolated are printed in square brackets.
   - Largely superseded by Vollmer [6].

4. Frédéric Plessis (ed.), [*Italici Ilias Latina*](https://archive.org/details/italiciiliaslati00plesuoft).
   Paris: Hachette, 1885.  Edition of the poem.
   - A Latin thesis with a full introduction (pp. V–LI): the name of the
     author, the date, the Silius Italicus question; Latin translations
     of Homer at Rome; the method, talent and purpose of the poem
     (imitation of Vergil and Ovid, errors, how it abridges); manuscripts
     and editions; the false name Pindarus.
   - The apparatus gives the readings of 13 manuscripts throughout and
     of three more (T C D) in part (p. XLIII); separate notes give the
     conjectures of earlier editors and some parallels in the *Iliad*.
   - Verses held to be spurious are printed below the text, with a
     short remark.
   - An index of names and subjects lists, for each name, the verses
     where it occurs with a short account of each scene.

5. H. E. Butler, [*Post-Augustan Poetry from Seneca to Juvenal*](https://archive.org/details/postaugustanpoet00butluoft).
   Oxford: Clarendon Press, 1909.  Includes a discussion of the
   *Ilias Latina*.
   - A short English account (pp. 160–163): earlier Latin translations
     of Homer, the uneven proportions of the books, the date, the
     acrostics, the name Pindarus and the attribution to Silius
     Italicus.

6. Friedrich Vollmer (ed.), [*Poetae Latini Minores*, vol. 2, fasc. 1–3](https://archive.org/details/p1poetaelatinimi02baeh).
   Leipzig: Teubner, 1911–1923.  Fasc. 3, *Homerus Latinus* (1913),
   revises Baehrens's edition of the *Ilias Latina*.
   - The margin of the text gives the line numbers of the *Iliad* that
     the poet follows, which also shows where he departs from Homer.
   - The preface gives the 24-book division, the evidence for the name
     Baebius, the manuscript families, the early printed editions and
     the history of scholarship.
   - The apparatus includes medieval quotations (e.g. Ermenricus) and
     short explanatory glosses.
