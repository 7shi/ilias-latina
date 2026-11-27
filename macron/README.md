# Macrons

The Latin text of The Latin Library ([../texts/ilias.txt](../texts/ilias.txt))
with its long vowels marked and consonantal u written v, for the Latin
of the translations and the readings, English and Japanese
([../commentary/](../commentary/README.md),
[../reading/](../reading/README.md)): the verses quoted in their section
files, the words cited from them and the Latin of the proper names.
The Latin page of each book on the website shows the text of The Latin
Library as it is, which stays the base text; only the spelling changes,
never a word.

## Spelling

The spelling follows the modern dictionaries and textbooks (the *Oxford
Latin Dictionary*, Ørberg, Wheelock):

- u and v are told apart, i and j are not (*Dīva*, *volucrum*, but
  *Iuppiter*, *eius*, *iam*); a capital V that is a vowel is written U
  (*Ulixēs*, *Ut*).
- A long vowel is marked with a macron; a syllable long only by
  position is not (*eius*, *maior*, *obicibus*).
- The marks of The Latin Library stay as they are (`protulerant*`,
  `Crēthōna<que>`, `<>` for verse 791).

The text reduces mechanically to that of The Latin Library: without
macrons, with U written V and v written u.

Readings of other editions cited in the commentary (*Pelopea juventus*,
*Latiis*, *ab Sume*) and the title *Ilias Latina* stay as they are
printed.

## Files

| File | Contents |
|---|---|
| [ilias-auto.txt](ilias-auto.txt) | the output of the macronizer, as it came, with the marks of The Latin Library put back |
| [auto.tsv](auto.tsv) | what the macronizer could not settle: forms it found ambiguous (`ambig`) or did not know (`unknown`), and verses it could not scan (`noscan`) |
| [REVIEW.tsv](REVIEW.tsv) | the forms checked: corrected where `final` differs from `auto`, kept where they are the same |
| [ilias.txt](ilias.txt) | the text after the review |
| [LEMMAS.tsv](LEMMAS.tsv) | the names in the tables of proper names, and a word of the commentary, whose form is not found in the poem, with the forms checked |

REVIEW.tsv has the columns `verse` (the number of The Latin Library),
`auto` (the form in ilias-auto.txt, which stands once in its verse),
`final` (the form after the review), `stage` and `note` (the grounds,
in short).  The stages are, in order:

1. `noscan`: the verses the macronizer could not scan, checked against
   the metre.
2. `unknown`: the forms it did not know, mostly Greek names, checked
   against the Greek and the metre.
3. `book1`, `book2`, …: each book read through, verse by verse, for
   the quantities the metre does not settle (syllables long by
   position, elided endings, the last syllable of the verse) and for
   endings that do not agree with the case or number.

Where the metre does not settle a Greek ending, the Greek quantity is
followed (*Phryges*, *Myrmidones*, nom. pl. -ες), except for the
nominative in -or from Greek -ωρ, which is short, as the dictionaries
give *Hector* and *Nestor* (*Prothoēnor*, *Elephēnor*, *Antēnor*).

LEMMAS.tsv has the columns `ll` (the form in the spelling of The Latin
Library, as the tables had it), `auto` (the form the macronizer gave,
the list of names sent once without scansion), `final` and `note`.

## Making the text

Johan Winge's [Latin Macronizer](https://alatius.com/macronizer/)
marked the vowels: `make auto` sends the verses to the online version
in two parts, scanned as dactylic hexameters and with u converted to v
([scripts/macronize.py](scripts/macronize.py)).  Before they are sent,
the marks of The Latin Library are taken out and a capital V before a
consonant is written U, since the macronizer takes a capital V for a
consonant.  This is done once; the pages it returns are kept in
`../tmp/macron/`.

`make text` applies REVIEW.tsv to ilias-auto.txt
([scripts/apply.py](scripts/apply.py)) and checks that the result
reduces to the text of The Latin Library.  ilias.txt is not corrected
by hand: a correction goes into REVIEW.tsv.

## Putting it into the commentary

`make replace` ([scripts/replace.py](scripts/replace.py), run once)
replaced the Latin in the spelling of The Latin Library in
commentary/{en,ja}/NN/, reading/{en,ja}/NN/, the two PROPER_NOUN.md
and PROPER_NOUN.tsv:

- a quoted verse (`> N TEXT`) became verse N of ilias.txt;
- each word in italics became its form in the verses quoted in the same
  file, else its form in LEMMAS.tsv, else its form in the whole poem
  where it has only one (a word before -que or -ve counting as well); a
  span with a word found nowhere was left as it was;
- the Latin of the proper names was looked up in the same way, and the
  spelling variants that became one form were merged (*Achiui /
  Achivi* to *Achīvī*, *Vlixes / Ulixes* to *Ulixēs*), with the links
  to them in PROPER_NOUN.tsv.

`make check` lists what was left unsettled.  The anchors of the proper
names on the website are taken from the names without their macrons
(templates/build.py), so they stayed as they were, except those of the
two merged names (`#achivi`, `#ulixes`).
