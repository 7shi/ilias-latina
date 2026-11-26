# Known-to-unknown method

A method of ordering information in a text so that the reader never
meets a new thing before the thing it hangs on.  It is meant for two
uses in this project, kept apart:

1. checking the existing commentary ([Checking the commentary](#1-checking-the-commentary));
2. reading the Latin text itself ([Reading the Latin](#2-reading-the-latin)).

The commentary review (1) has now been completed across the entire poem
(Books 1 to 24) in parallel for both the English and Japanese commentaries.
The reading of the Latin text itself (2) has also been completed for
the whole poem, in Japanese and in English, in [reading/](../reading/).

## Source

The method is taken from the slides of Ayato Kanada (金田礼人,
University of Electro-Communications) for an academic lunch seminar at
the Robotics Society of Japan's 2026 conference (4 September 2026), on
writing papers in hardware research:

- Slides (Japanese): <https://speakerdeck.com/ayatokanada/hadowea-kenkyuu-de-kokusai-toppu-kaigi-o-mezasu-iros-2027-deno-ronbun-saitaku-o-mezashi-te>
- Related post: <https://x.com/AyatoKanada/status/2096017893330985012>

Most of the slides concern the conferences and the problems peculiar to
hardware research.  The part used here is the advice on writing with
generative AI: an AI is good at making sentences sound right but cannot
repair a text whose logic or order is broken, so the author builds the
skeleton first with the "known to unknown" rule and has the AI polish
it.  What follows is a reconstruction for this project, not a summary
of the slides.

## The method

**Rule.**  In each sentence the front carries what the reader already
knows and the back carries what is new.  The new thing at the back of
one sentence is the known thing at the front of the next:

> A (known) → B (new); B (known) → C (new); C (known) → D (new)

A text built so has a chain the reader can follow without looking back.

Three working rules go with it:

- **Two subjects at most.**  A sentence deals with no more than two
  principal things (persons, places, notions), and says how they are
  related.  A third is a sign that the sentence should be split.
- **Known to the reader, not to the writer.**  What matters is what
  this reader has in hand at this point.  A person named several pages
  or sections ago, or in another book, may have been forgotten, and is
  introduced again with a short description.
- **Skeleton first.**  The order of introduction is settled before the
  sentences are polished.  A model can improve wording; it cannot make
  up for a thing that is used before it is introduced.

**In this poem.**  The *Ilias Latina* is full of things a reader without
Homer does not know and which are named in a way that hides who or
what they are: patronymics (*Pelides*, *Atrides*), Roman names for Greek
figures (*Orcus* for Hades, *Iuppiter* for Zeus), peoples under several
names (*Grai*, *Danai*, *Achiui*).  Each is, to such a reader, a new
term; two or three of them in one sentence without anything to hang on
is the failure the method is meant to prevent.

The commentary of 1–8 shows the chain at work.  It begins from the
anger within an army, the ground the reader has from the first line;
the Greeks, sailing against Troy, bring in the army; their foremost
warrior Achilles, introduced as *Pelides*, "son of Peleus", is built on
the Greeks; his opponent, *Atrides*, "son of Atreus", on Achilles; and
only then is Atrides said to mean Agamemnon, the king who leads the
expedition.  Each new name is attached to a thing already given, and
the sentence says whom it means last.

## 1. Checking the commentary

The commentary is an essay on each section ([Policy](README.md#policy)),
so the check is on the order in which it brings things in, not on its
content.  For each sentence of a section, mark the known (front) and
the new (back) and look for:

- a sentence whose front is not given by what comes before it or by the
  verses the reader has just seen (the verses count as given for the
  names they show, but not as explained);
- a sentence with three or more principal things;
- a name, patronymic or periphrasis that is used and only explained
  later, or never explained;
- a person or place that comes back after a long gap, or in another
  book, with no short description to bring it to mind.

The result is a report, section by section, with the sentences marked
and the reason.  The report is made first; corrections are made
afterwards, in the section files, and are committed apart from the
report, as the corrections to the generated sections were
([README](README.md#commentary)).  The marking is made by a model and
is judgement, not proof: a flagged sentence may be right, and the
check is to be adjusted on a few sections before it is run on the
rest.

For new generation, the rule and the two-subject limit may be added to
the instructions of [scripts/generate.py](scripts/generate.py), but that changes how the
sections are made and is not part of this check.
 
This review has now been completed across all 24 books of the *Ilias Latina*,
verifying and refining both the English (`commentary/en/`) and Japanese
(`commentary/ja/`) commentary files.

## 2. Reading the Latin

A traditional commentary on the Latin takes the verse word by word and
explains each form and construction; it is a great labour and is
written for readers who already read Latin.  The method suggests
another form: take the sentence **in the order in which the Latin
gives it**, and at each step add one or two new elements to what is
already settled, saying what each new word does to the whole.

Verse 1, *Iram pande mihi Pelidae, Diua, superbi*, as a sketch:

| Step | Word | What the reader now holds |
|------|------|---------------------------|
| 1 | *Iram* | An accusative: "wrath", the object of something to come |
| 2 | *pande* | An imperative: "show"; the frame is "show the wrath" |
| 3 | *mihi* | Dative: shown "to me", the speaker |
| 4 | *Pelidae* | Genitive: whose wrath, "of Pelides" (the son of Peleus) |
| 5 | *Diua* | Vocative: who is asked, the goddess |
| 6 | *superbi* | Genitive agreeing with *Pelidae*: the proud Pelides |

The scattered order of verse poetry (hyperbaton, here *Pelidae* and
*superbi*) is resolved at the point where the second word comes in,
which is where the reader meets it, and not in a note outside the line.
The frame (verb and its object) is given first and the rest is hung on
it.

The form, the unit and the place of the reading were settled by trying
it on verses 1–8 and have been carried through the whole poem.  The
reading is written in Japanese or English sentences, each bringing in
one Latin word, which stands in the sentence as a loanword, in the
order of the verse.  Its unit is the section of the commentary: the files are kept
apart from the commentary under the same names,
`reading/{ja,en}/NN/VVVV.md`, so that the commentary and the reading of
a passage can be shown side by side, as parallel views of one text.
The reading follows the Latin text and draws on the commentary of its
language only for identifications and for what each word does; it is
not made from the notes of the editions.  The
[Japanese readings](../reading/ja/README.md) and the
[English readings](../reading/en/README.md) record how they were
drafted by models and corrected by hand, book by book.

## 3. Practical observations

The review and parallel refinement of the commentary across Books 1 to 24
(the entire poem) has now been completed for both the English
(`commentary/en/`) and Japanese (`commentary/ja/`) texts. The notes and
conventions gathered during this work are organised below into general
principles, English commentary, and Japanese commentary.

### General principles

- **No content additions or deletions**: The commentary texts are
  already proofread and balanced. Do not add outside explanations or
  omit existing epithets. Adjustments must be strictly limited to
  phrasing, sentence splitting, word order, and punctuation to smooth
  the flow from known to unknown.
- **Readability over mechanical glosses**: Avoid turning narrative
  commentary into rigid dictionary definitions. Natural cadence and flow
  take precedence over heavy expository devices.
- **Split and chain (End-Focus)**: When an opening or complex sentence is
  overloaded with relative or participial clauses, splitting it allows
  the focus at the end of the first sentence to become the known anchor
  at the front of the next, without altering words (e.g., *...wrath of
  Achilles, called proud Pelides. This wrath brought...*).
- **Punctuation and syntactic smoothing**: Use dashes, semicolons, or
  parenthetical phrasing (e.g., *Thetis—whom she calls Doris’ daughter—*)
  to untangle embedded structures rather than rewriting them.
- **Cross-section continuity**: Anchor the opening sentence of a section
  to the concluding events of the previous section or the opening words
  of the Latin verse, preserving the chain across section boundaries.

### English commentary

- **Active transitions over passive idioms**: Avoid illogical uses of
  *gives way to* when an active assault or pressure causes the opponent's
  reaction (e.g., *their organized pressure now gives way to the enemy’s
  panic* → *before their organized pressure, the enemy breaks into panic*;
  *failing resistance gives way to a mortal wound* → *succumbs to a mortal
  wound*). Reserve *gives way to* for natural temporal or thematic shifts
  where one state or topic replaces another (e.g., *the contrast between
  rejoicing and suffering now gives way to grief*).
- **Grammatical parallelism**: Keep coordinated elements in the same
  category (e.g., *anger, quarreling, and near-violence* rather than
  mixing nouns with adverbial phrases like *almost armed violence*).
- **Relational clarity and agency**: Ensure that agent and patient
  relationships remain immediately recognizable in condensed phrasing,
  especially in descriptions of combat and divine intervention.

### Japanese commentary

The Japanese commentary was revised to eliminate translation artefacts
and restore natural Japanese syntax while preserving the known-to-unknown
information order:

- **Abrupt endings from colon glosses**: Resolve dangling quotation
  endings (such as 「〜であると。」) into complete nominal or copula
  conclusions (「〜という願い／問いである。」).
- **Inanimate subjects and literal idioms**: Smooth unnatural English
  calques, such as *give way to* / *yield to* (rendered literally as
  「〜へと道を譲る」「〜へと場を譲る」「〜へと譲られる」), *makes X seem*
  (「〜と思えないようにしている」), *receives a full description*
  (「詳細な描写を受ける」), or *offers a different visible expression*
  (「〜の異なる目に見える表現を提供している」), into natural Japanese
  cadence (「〜に代わり、…が訪れる／前面に押し出される」「〜へと焦点を移す」「〜を経て、両者はついに直接の激突へと突入する」「〜を差し置いて、…がすべてに優先する」「〜に続き、視線は直ちに…へと向けられる」「〜に続き、対立は…へと発展する」「〜とは到底見えない」「詳細に描写される」「〜は省かれ、…のみが推し進められている」「〜のまた別の目に見える形を示している」「〜の隔たりは解け、…が実現する」「大乱戦から、一人の敵手を標的とした殺害へと焦点が絞られる」「〜の圧迫の前に、敵軍は恐慌をきたして総崩れとなる」「〜の情景に代わり、…凄惨な情景が立ち現れる」「〜の猛攻の前に、戦場は…敗走の様相を呈する」).
- **Causative and resultative calques**: English `makes X [adj/noun]`
  is often translated mechanically as 「Xを〜ものとしている」 or
  「Xを〜の一部としている」. Recast these into natural descriptive or
  thematic expressions (e.g., *makes the duel more than a private quarrel*
  → 「単なる私闘を超え、戦争全体の終結をもたらし得るものとなる」; *makes Paris both her flame and...*
  → 「彼女の情熱の炎であると同時に、…としても描かれる」; *make their disappointment part of the action*
  → 「失望を生々しく伝えている」; *makes Diomedes conspicuously visible*
  → 「ひときわ目覚ましい存在感を放つ」; *make the shared cost... visible*
  → 「共通の惨禍をまざまざと可視化している」; *makes the change... much more abrupt*
  → 「転換ははるかに唐突な印象を与える」; *makes love explicitly the ache...*
  → 「苦痛を明確に「愛」の痛みとして位置づけている」; *makes both armies formidable*
  → 「双方が互いに荒れ狂う強敵として際立たせられている」; *makes divine intervention decisive*
  → 「神の介入が決定的要因として描かれる」; *making the chain of deaths more direct*
  → 「報復の連鎖をより直接的なものとして描き出している」).
- **Dative / Benefactive idioms**: Recast English `gives X [noun]` (e.g.,
  *gives the Greeks a formidable champion*, *gives the Trojans an immediate kill*)
  away from literal translation like 「Xに〜を提供する／与える」 into natural
  predicative flow (「Xにとって〜となる」「Xに〜をもたらす」「今度はX側が間髪を容れず戦果を挙げる」).
- **Contrastive narrative calques**: Structures like *turns what in Homer is X into Y*
  should avoid literal stiffness (「ホメロスがXとしているものをYとしている」)
  and use natural contrastive transitions (「ホメロスではXであったものが、Yへと転換されている」;
  *turns the slaughter into a striking success* → 「夜襲の殺戮は目覚ましい成功へと昇華され」).
- **Internal repetition from mechanical pronoun substitution**: When resolving
  English pronouns, avoid clumsy repetitions within the same sentence
  (e.g., *spots the approaching scout before the scout notices...* → instead
  of 「斥候が…近づいてくる斥候を」, use 「近づいてくる斥候ドロンが自分たち二人に気づく前に、遠くからその姿を捉える」).
- **Action sequences and temporal transitions**: Avoid translating
  *A and B follow one another without further exchange* as 「AとBはそれ以上のやり取りもなく互いに続いている」;
  use decisive temporal flow (「余計な言葉を交わす間もなく、Aの直後にBが下される」).
- **Negative condition and privative calques**: Expressions like *leaves X without Y*
  or *has not left X in [control/possession]* should avoid literal stiffness
  (「XをYを欠いたままにした」「Xに…の支配を委ねたわけではない」) and use natural
  state descriptions or concessive reasoning (e.g., *leaves the duel without the settlement...*
  → 「一騎打ちが本来もたらすべきであった決着は宙に浮いたままとなった」;
  *has not left the Trojans in undisputed control* → 「ヘクトルが勝利を収めたからといって、トロイア勢が戦場を意のままに支配できたわけではない」).
- **Relational clarity in relative clauses**: Clarify ambiguous agent/patient
  relationships resulting from condensed English phrasing (e.g., *whose wrong has
  brought war upon them* translated as 「戦争を引き起こした夫」, which made Menelaus
  sound like the instigator rather than the wronged party → clarified as
  「妻を奪われ、トロイアに戦争をもたらした当の夫」).
- **Enjambment and suspended syntax descriptions**: English critical terms
  referring to verse enjambment (*the sentence running on leaves X in flight*,
  *the unfinished 'while' carries the action forward*) can sound clumsy if
  translated word-for-word as 「続く文は…をとどめたままにしている」「未完の句は行動を先へと進める」.
  Clarify the poetic/syntactic device in natural Japanese (「文が次行へと跨がれることで…」「未完の接続詞（dum）が、物語の展開を次節へと引き継いでいる」).
- **Alternating correlatives**: Literal repetition of English *now X, now Y*
  (Latin *modo ... modo ...*) as 「今やXに、今やYに」 can be monotonous; recast
  naturally when describing fluctuating battlefield fortunes (「ある時はXに、ある時はYに」).
- **Fronted subordinate clauses (chronological flow)**: Invert English
  trailing clauses (such as *...nearly leads to X, until Y restores order*)
  into natural Japanese chronological progression (「危うくXへと発展しかけるが、Yが秩序を回復する」)
  rather than fronting the until-clause (「Yが秩序を回復するまで、危うくXへと発展しかける」).
- **Repetitive connective pronouns**: Avoid mechanical repetition of
  「それはまた」 for English *It also...*; use implicit or varied transitions
  (「また、」「さらに、」「ラテン語詩はまた、」「これはまた、」).
- **Collapsing duplicated predicates**: When an English verb governs
  coordinated clauses (`sends [A] into... and [B] through...`), unify
  them under a single Japanese verb rather than repeating the same verb
  (「〜を送り込み、…を送り込む」).
- **Untangling nested modifiers**: Split sentences or recast frame markers
  where multiple relative clauses stack upon a single noun (「〜神官が…奪われた神である」;
  「ホメロスがヘパイストスがアキレウスのために作る描写をする武具は」
  → 「ホメロスにおいてヘパイストスがアキレウスのために鍛造する武具は」),
  letting each relation stand clearly.
- **Register and word choice**: Avoid incongruous modern loanwords
  (e.g., 「アピール」 → 「呼びかけ」) and imprecise calques (e.g.,
  *aftermath* as 「後日談」 → 「その余波」; *compensate himself* as
  「自らを埋め合わせる」 → 「その埋め合わせをする」; *volatile energy* as
  「揮発性のエネルギー」 → 「集団的で爆発しやすいエネルギー」;
  *this glimpse of...* as 「この垣間見」 → 「〜を垣間見せる叙述」).

