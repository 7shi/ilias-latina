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
macrons, with U written V and v written u.  The anchors of the proper
names on the website are taken from the names reduced in this way, so
they stay as they were.

## Files

| File | Contents |
|---|---|
| [ilias-auto.txt](ilias-auto.txt) | the output of the macronizer, as it came, with the marks of The Latin Library put back |
| [auto.tsv](auto.tsv) | what the macronizer could not settle: forms it found ambiguous (`ambig`) or did not know (`unknown`), and verses it could not scan (`noscan`) |
| [REVIEW.tsv](REVIEW.tsv) | the forms checked: corrected where `final` differs from `auto`, kept where they are the same |
| [ilias.txt](ilias.txt) | the text after the review |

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
followed (*Phryges*, *Myrmidones*, nom. pl. -ες).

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
