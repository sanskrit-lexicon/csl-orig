# License survey of the `v02` dictionaries

**Survey date:** 2026-12-04  
**Scope:** the 46 dictionary folders in `v02/` (`abch`–`yat`)  
**Basis:** the effective `<availability>` element in each `v02/<code>/<code>header.xml`. XML comments are ignored.  
**Companion data:** [`docs/LICENSE_SURVEY.csv`](LICENSE_SURVEY.csv)  
**Root `LICENSE`:** pointer to the per-dictionary header files; it states no license of its own.  
**`CITATION.cff`:** directs users to the per-dictionary header files for usage and citation terms.

## Method and caveats

- In this checkout, no dictionary folder is missing its header file. However, `v02/fri/friheader.xml` is **0 bytes** (its `fri-meta2.txt` is also empty), so it has no usable metadata and is treated below as "no license metadata".
- `v02/lan/lanheader.xml` contains an older CC BY-NC-SA 3.0 paragraph inside an XML comment. The effective, uncommented grant is **CC BY 4.0**.
- `v02/etymology_stats/` is not a dictionary and is excluded from the survey.
- The table records what each header says. It is a metadata audit, not legal advice; it does not decide whether a stated grant is legally valid or whether an underlying historical dictionary is also in the public domain.

## Summary

| License / status | Count | Dictionary codes |
|:---|---:|:---|
| CC BY-NC-SA 3.0 | 35 | `acc`, `ae`, `ap90`, `ben`, `bhs`, `bop`, `bor`, `bur`, `cae`, `ccs`, `gra`, `gst`, `ieg`, `inm`, `krm`, `mci`, `md`, `mw`, `mw72`, `mwe`, `pd`, `pe`, `pgn`, `pui`, `pw`, `pwg`, `sch`, `shs`, `skd`, `snp`, `stc`, `vcp`, `vei`, `wil`, `yat` |
| GPL-3.0 | 7 | `abch`, `acph`, `acsj`, `armh`, `lrv`, `nmmb`, `nybj` |
| CC BY 4.0 | 2 | `lan`, `pwkvn` |
| All rights reserved / permission required | 1 | `ap` |
| No license metadata | 1 | `fri` |
| **Total** | **46** | |

The dominant license is **CC BY-NC-SA 3.0** (35 of 46). Seven dictionaries use **GPL-3.0**, two use **CC BY 4.0**, one is explicitly **not open** (`ap`), and one has **no usable header metadata** (`fri`).

## Full table

| # | Code | Dictionary | License stated in header | Copyright holder | Terms / notes |
|---:|:---|:---|:---|:---|:---|
| 1 | `abch` | Abhidhānacintāmaṇi (Hemacandra) | GPL-3.0 | Not stated | Header text: "GNU GPL v3.0." |
| 2 | `acc` | Aufrecht, Catalogus Catalogorum | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 3 | `acph` | Abhidhānacintāmaṇipariśiṣṭa | GPL-3.0 | Not stated | Header text: "GNU GPL v3.0." |
| 4 | `acsj` | Abhidhānacintāmaṇiśiloñcha | GPL-3.0 | Not stated | Header text: "GNU GPL v3.0." |
| 5 | `ae` | Apte, Student's English-Sanskrit Dictionary | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 6 | `ap` | Apte, Revised Practical Sanskrit-English Dictionary (1957–59) | All rights reserved / permission required | © 1957–1959 Prasad Prakashan; © 2014 The Sanskrit Library and Thomas Malten | No storing or reproduction without permission of Prasad Prakashan |
| 7 | `ap90` | Apte, Practical Sanskrit-English Dictionary (1890) | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 8 | `armh` | Halāyudha, Abhidhānaratnamālā | GPL-3.0 | Not stated | Header text: "GNU GPL v3.0." |
| 9 | `ben` | Benfey, Sanskrit-English Dictionary (1866) | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 10 | `bhs` | Edgerton, Buddhist Hybrid Sanskrit Dictionary | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 11 | `bop` | Bopp, Glossarium Sanscritum (1847) | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 12 | `bor` | Borooah, English-Sanskrit Dictionary | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 13 | `bur` | Burnouf, Dictionnaire classique sanscrit-français (1866) | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 14 | `cae` | Cappeller, Sanskrit-English Dictionary (1891) | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 15 | `ccs` | Cappeller, Sanskrit-Wörterbuch | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 16 | `fri` | FRI (Frisch's reader) | No license metadata | None | `friheader.xml` is 0 bytes; no `<availability>` element |
| 17 | `gra` | Grassmann, Wörterbuch zum Rig-Veda | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 18 | `gst` | Goldstücker, Dictionary, Sanskrit and English | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 19 | `ieg` | Sircar, Indian Epigraphical Glossary | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 20 | `inm` | Sörensen, Index to the Names in the Mahābhārata | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 21 | `krm` | Ramasubba Sastri, Kṛdantarūpamālā | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 22 | `lan` | Lanman, Sanskrit Reader (1906) | CC BY 4.0 | © 2019 Thomas Malten | Attribution only; old CC BY-NC-SA 3.0 clause is commented out |
| 23 | `lrv` | Vaidya, Standard Sanskrit-English Dictionary (1889) | GPL-3.0 | Not stated | Header text: "GNU GPL v3.0." |
| 24 | `mci` | Mehendale, Mahābhārata Cultural Index | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 25 | `md` | Macdonell, Sanskrit-English Dictionary (1893) | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 26 | `mw` | Monier-Williams, Sanskrit-English Dictionary (1899) | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 27 | `mw72` | Monier-Williams, Sanskrit-English Dictionary (1872) | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 28 | `mwe` | Monier-Williams, English-Sanskrit Dictionary | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 29 | `nmmb` | Nāmamālikā | GPL-3.0 | Not stated | Header text: "GNU GPL v3.0." |
| 30 | `nybj` | Nyāyakośa | GPL-3.0 | Not stated | Header text: "GNU GPL v3.0." |
| 31 | `pd` | Pune dictionary (Gatage et al.) | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 32 | `pe` | Vettam Mani, Purāṇic Encyclopedia | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 33 | `pgn` | Sharma, Personal and Geographical Names in the Gupta Inscriptions (1978) | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 34 | `pui` | Dikshitar, Purāṇa Index | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 35 | `pw` | Böhtlingk, Sanskrit-Wörterbuch in kürzerer Fassung (1879–89) | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 36 | `pwg` | Böhtlingk & Roth, Sanskrit-Wörterbuch | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 37 | `pwkvn` | Böhtlingk, Sanskrit-Wörterbuch in kürzerer Fassung: Nachträge und Verbesserungen | CC BY 4.0 | © 2022 Thomas Malten | Attribution only; no non-commercial or share-alike restriction |
| 38 | `sch` | Schmidt, Nachträge zum Sanskrit-Wörterbuch (1928) | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 39 | `shs` | Jīvānanda Vidyāsāgara, Śabdasāgara (1900) | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 40 | `skd` | Rādhākāntadeva, Śabdakalpadruma | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 41 | `snp` | Meulenbeld, Sanskrit Names of Plants | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 42 | `stc` | Stchoupak, Dictionnaire Sanskrit-Français | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 43 | `vcp` | Tarkavācaspati, Vācaspatya | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 44 | `vei` | Macdonell & Keith, Vedic Index of Names and Subjects | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 45 | `wil` | Wilson, Dictionary in Sanscrit and English | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |
| 46 | `yat` | Yates, Dictionary in Sanscrit and English (1846) | CC BY-NC-SA 3.0 | © 2014 The Sanskrit Library and Thomas Malten | Non-commercial; share-alike; attribution |

## Key evidence from the headers

**CC BY-NC-SA 3.0** (35 dictionaries) — for example, `v02/ap90/ap90header.xml`:

> Copyright © 2014 The Sanskrit Library and Thomas Malten. All rights reserved other than those granted under the Creative Commons Attribution Non-Commercial Share Alike license available in full at `//creativecommons.org/licenses/by-nc-sa/3.0/legalcode` … Permission is granted to build upon this work non-commercially, as long as credit is explicitly acknowledged exactly as described herein, and derivative work is distributed under the same license.

**GPL-3.0** (7 dictionaries) — the whole availability statement in each of these headers is:

> GNU GPL v3.0.

That is the case for `abch`, `acph`, `acsj`, `armh`, `lrv`, `nmmb`, and `nybj`.

**CC BY 4.0** (2 dictionaries):

- `v02/lan/lanheader.xml`: "Copyright © 2019 Thomas Malten … Creative Commons Attribution 4.0 International License …"
- `v02/pwkvn/pwkvnheader.xml`: "Copyright © 2022 Thomas Malten … Creative Commons Attribution 4.0 International License …"

**All rights reserved** (`ap`):

> Copyright © 1957-1959 Prasad Prakashan. Copyright © 2014 The Sanskrit Library and Thomas Malten. No part of this publication may be stored, transmitted, retransmitted, lent, or reproduced in any form or medium without the permission of Prasad Prakashan.

**No license metadata** (`fri`): `v02/fri/friheader.xml` is a zero-byte file. There is no statement to interpret.

## Repository-level metadata

The root `LICENSE` now contains only a pointer to `v02/<code>/<code>header.xml`; it does not state a license of its own. That is the appropriate form for this repository because no single license covers the collection.

Before that change, the root `LICENSE` was the canonical **CC BY-SA 4.0** legal text. No dictionary header stated CC BY-SA 4.0:

- **45 headers stated different terms**: 35 CC BY-NC-SA 3.0, 7 GPL-3.0, 2 CC BY 4.0, and 1 all-rights-reserved (`ap`).
- **1 header could not be checked** because it was empty (`fri`).
- The difference was substantive, not just a version string: CC BY-SA 4.0 permits commercial use and does not contain the NonCommercial restriction present in the 35 CC BY-NC-SA 3.0 headers; it is also not the GPL, and it grants rights that `ap` does not grant.

`CITATION.cff` now follows the same approach: it declares no repository-wide license and directs users to each dictionary's header file for usage and citation terms.

Two operational signals also need reconciliation:

- `.github/workflows/regenerate-hwnorm1-sqlite.yml` excludes `pd` "due to copyright", although `pd`'s header states CC BY-NC-SA 3.0.
- The same workflow includes `fri`, whose header is empty. That may be covered by a separate agreement, but the repository itself does not record one.

These may reflect separate agreements. If so, they should be documented next to the headers so the metadata and the operational practice do not contradict each other.

## Recommendation

1. **Keep the root `LICENSE` as a pointer only.** The per-dictionary headers are the specific, authoritative statements; the root file should not assert a single license over the collection.
2. **Keep `CITATION.cff` aligned with the headers.** It should continue to avoid claiming a single repository-wide license and should point users to the applicable header file.
3. **Resolve `fri` with the rights holder before relying on it.** Until then, treat it as "license unknown", not as open content.
4. **Treat `ap` as the non-open exception.** Its header requires permission from Prasad Prakashan for storage or reproduction; downstream redistribution needs a separate decision.
5. **Consider normalizing future headers** to SPDX identifiers or a machine-readable license field, without retroactively changing any existing grant.

---

*This survey was generated from the `v02` header files in this working tree. It is a metadata audit, not legal advice.*
