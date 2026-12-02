---
name: conlang-and-linguistics
description: Guides constructed language (conlang) design with a 5-step practical workflow (profile, phonology, lexicon, writing system, font making) and diachronic historical linguistics for realism (proto-language, regular sound changes, dialects, loanwords). Use when creating a constructed language, name generator, writing system, or language family.
version: 1.0.0
sources:
  - https://www.youtube.com/watch?v=pdyfO5NCIlY
  - https://www.youtube.com/watch?v=um9Y-BT19ZM
---

# Conlang Design & Historical Linguistics

Combines two approaches: a **Practical Writer's Guide** (profile -> sound -> word -> script -> font) and **Diachronic Realism** (languages feel real through **time and history**, not "vibes").

> **Core Principle:** *"Believable fantasy languages begin not only with rules but with simulated history. Do not start with a dictionary; start with a proto-language."*

## 1. Step 1: Language Profile and Ethnolinguistic Map

Set the language's place on the map and its social status:
- **Who speaks it, where, and when?** Is it a living *lingua franca*, endangered, or an ancient/dead language of magic?
- **Real-World Inspirations:** Pick languages you are passionate about and whose history you respect (not only Latin/Greek/Old Norse; also Sanskrit, Arabic, Welsh, Japanese, etc.). Use inspiration as a structural template, not decoration.
- **World/Lore Link:** The culture's sense of time, magic, or environment should shape grammar and script (e.g. a mood for temporal uncertainty; a sacred circle reflected in the alphabet).

## 2. Step 2: Phonology (Sound Inventory and Phonotactics)

- **IPA (International Phonetic Alphabet):** Fix the consonant and vowel inventory in IPA (mind pronounceability for RPG/spoken use).
- **Phonotactics:** Decide how syllables are built (`CV`, `CVC`, `CCVC`) and which sounds can stand together.
- **Suggested External Tools:** *Vulgarlang* (fast phonology + grammar + lexicon), *Awkwords* (pattern-based words, e.g. `CVC(A)`), *Lexifer*, *Gen*.

## 3. Step 3: Proto-Language, Roots, and Diachronic Sound Changes (Simulated History)

Apply **regular sound change** so the language does not feel "artificial":
1. **Create Simple Roots:** Basic roots that carry meaning (e.g. `*kalati`).
2. **Apply Ordered, Regular Sound Rules:**
   - E.g. 1: Vowel raising (`a -> e` before a following high vowel `i/u`): `kalati -> kelati`
   - E.g. 2: Softening of initial hard/aspirated stops (`kh -> k`, or `p -> f` between vowels)
   - E.g. 3: Final vowel loss (apocope): `kelati -> kelet`
   - E.g. 4: Final consonant weakening (lenition): `kelet -> keleth`
   - *Rule:* Apply changes **consistently**; if a few words do not follow, make them **loanwords** that arrived after the change!
3. **Traces of Old Spelling:** As in English `knight`, keeping an old spelling after the sound changes adds instant depth.

## 4. Step 4: Dialect Split and Loanwords

- **Dialects:** Geographic separation (North vs. South) produces different rules:
  - North: `th -> f` (`keleth -> kelef`)
  - South: initial `k -> ky` (`keleth -> kyeleth`)
- **Language Contact and Borrowing:** War, trade, or shared religion creates contact. Loanwords adapt to the recipient language's phonotactics:
  - *Historical Example (Latin -> Welsh):* Welsh does not allow initial `st-/sk-`, so it prepends a vowel (`schola -> ysgol`, `scribere -> ysgrifennu`).

## 5. Step 5: Writing System (Orthography) and Font Making

### Writing System Types
- **Alphabet:** Consonants and vowels are separate letters (easiest to type).
- **Abugida:** The consonant is the base character; vowels are added with top/middle/bottom diacritics (Devanagari, Tengwar).
- **Abjad:** Vowels are mostly unwritten (Arabic, an impure abjad).
- **Syllabary:** Each character is a syllable (Japanese kana).
- **Logogram:** Each symbol is a whole word/concept (Chinese; or Arrival-style circular symbols).
- **Inspiration Tools:** *Omniglot* (list of constructed scripts), *Grapheon* (evolutionary glyph generator).

### Font Making (Calligraphr Workflow)
1. Download the free 75-character template from `calligraphr.com`.
2. Fill it in on a digital tablet or print it and write by hand, then upload by QR code/file.
3. Adjust letter alignment (especially joins in cursive/connected scripts) and download `.otf` / `.ttf`.
4. **Non-English Sounds / Abugidas:** Use extra character slots for long vowels or aspirated consonants; for abugida/abjad, put each consonant's 3 diacritic variants in separate slots. (Stacking systems such as Korean Hangul are not supported in the simple template; use software settings for right-to-left / top-to-bottom.)

## 6. Related Tools and Scripts

- `scripts/conlang_wordgen.py`: Awkwords/Lexifer-style pattern-based (`CVC(A)`) word and root generator.
- `scripts/conlang_diachronic_evolver.py`: Regular sound change engine (SCA), dialect forker, and loanword phonotactic adapter (includes a Latin -> Welsh example).
- `tools/data/ipa_and_scripts_reference.json`: IPA inventory presets, writing systems, and external tool directory.
- `tools/schemas/conlang_profile.schema.json` and `tools/templates/conlang_profile_worksheet.md`.
