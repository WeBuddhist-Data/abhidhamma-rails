# pi-2 standard-term termbase: APPROVED

Approved by the user on 2026-11-30 ("Approve it"), after the review (review-terms.md) and the corrections (correct-brief.md, corrections-log.md; the user: "Yes, apply all", including every decision as the review recommends), following AI_translation/audience_profile/tipitaka-practitioner.md.

Still open, not part of this approval: a Marathi reader to confirm D19 and the new Marathi neuters; पटिसम्भिदा instead of प्रतिसम्भिदा; an optional मनोविज्ञान footnote; the pi-1 back-port (pi1-backport-proposal.md, a proposal only).

sha256 of the approved files:

    11c7a26d2b56b5311213101d8d2a0602417bb0d456f6ee390015db58f7c54674  pi-2-pali-hindi-termbase-std.md
    cfdf9050656885a9eb1fad54948c0d5bdbb0f8ff0087661059dc855b14fc422c  pi-2-pali-marathi-termbase-std.md
    c6a5d61123de88003680856901c1727f254156c6bd364ef894111e6943a98a6f  footnotes-hi.tsv
    c8b347e46f0b11988ac6740d1ac2b46dd6edd2017f598bf1ab887d402f25a996  footnotes-mr.tsv
    b6a33f880dfd6a03ed18d82f134a6a3d4b0e6b259bde0784072c1a9c56334dfa  brackets.tsv
    4d87b8afd26189a819156be5d33df7f16ac59ac4272368a514f1a642065fad45  term-list.md

## Re-approved 2026-12-01 (termbase in line with the Hindi text; the user: keep going without asking)

The user said "now dont ask me anything, keep going, but dont commit" (2026-12-01), which approves the termbase proposals
of `hi/report.md` (steps 5 and 6). `profile_rules.py` has a final `SYNC` stage (36 Hindi, 17 Marathi entries); `build_std.py`
now reads the plain Hindi termbase from `backup-hi-plain/` (the in-use copy has been the std termbase since 2026-11-30).
Before the change, `build_std.py --write` reproduced the approved files byte for byte. The previous files are kept in
`backup-before-termbase-fix/`; the hashes above stay as the record. Changed files:

    2392da79d96b46d460840a4e36c4cb8d202b68b5a5fd6c2746e738668ddceb94  pi-2-pali-hindi-termbase-std.md
    25eddb2b2873c3fc0fa263c71cc4a683ebecfd782dee760f07896baf49cce860  pi-2-pali-marathi-termbase-std.md

Unchanged: `footnotes-hi.tsv`, `footnotes-mr.tsv`, `brackets.tsv`, `term-list.md` (hashes as above).

