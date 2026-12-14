# Message to the maintainer of RiskAverseTech/assuming-rh

Status: letter for Luis to review and send. Nothing has been sent. Suggested channel: a GitHub issue on the repository, or the "suggest a correction" link on any entry page, since the README gives no other contact. Suggested subject: "Human-audited rows for your catalogue, and a joint relabel proposal for PARI, Sage and Magma".

---

Dear Jaz,

I am writing about assuming-rh. I have been using it for the last two weeks while preparing a short paper on which Riemann hypothesis each conditional algorithm in computational number theory and complexity needs, and which of the 2026 Lean artefacts covers it. Your catalogue is the best map of the question that exists, and the paper says so. I would like to propose that we coordinate before I post it.

What I have that you may want:

1. Fifty-one rows audited by hand against the primary sources where I could reach them, with the hypothesis quoted verbatim and an epistemic grade on every row ([V] primary read, [S] secondary named, [I] inference). Twenty-eight of them correspond to entries of yours. For those I can send the rows in your YAML format so that the entries can move from `ai-classified` to `human-checked`, with the open questions that remain written in.

2. A second layer that your proof-status file does not yet record: the OpenAI release of 12 December claims the extended Riemann hypothesis for every Dedekind zeta function and existential statements for finite-order Hecke and Artin L-functions, with Lean developments whose review status is "unchecked". I have mapped each of your ERH-Dedekind and GRH-Hecke entries that I audited to the exact declaration that would discharge it, and written down the fidelity gaps (existential form, finite order only, poles on the line not excluded for Artin). You may want a status such as "claimed, unreviewed" between `still-conditional` and `unlocked`.

3. Two small results that answer a question your software page raises. For a quadratic field, the Riemann hypothesis for Dirichlet L-functions alone implies that the small prime ideals generate a subgroup of odd index in the class group, and nothing more; this is the genus-character case that your Bach entry mentions. And Proposition 3 of Adleman and Lenstra is a Chebotarev condition in a non-abelian Kummer field whenever the degree has an odd prime factor, which places the deterministic irreducible-polynomial algorithms in the same family as Hooley.

4. A short record of what the PARI developers said on pari-users on 6 December: Allombert confirmed the Hecke dependence of the class group bound and pointed out a second use of GRH in `bnfinit`, the residue of the Dedekind zeta function; Page added that the residue step is now unconditional for fields abelian over Q. Your software page is right and could be split into those two steps.

What I would like to propose:

- A joint relabel proposal to the PARI, Sage and Magma maintainers, with three flags in place of the single word GRH: "RH-Dirichlet-certified", "ERH-Dedekind-claimed" and "GRH-Hecke-claimed". Your taxonomy already has the codes; the flags would be their software-facing names. I prefer to send it jointly.

- A fixed version of your dataset to cite (commit hash and date), and a link from my data files to your entries by slug, which is already how the rows are written.

I also want to credit the catalogue correctly. How would you like to be named: by handle, by name, as a co-author of the data note, or as the maintainer of a cited dataset under CC BY 4.0? And is there a preferred way to send the YAML rows, as a pull request or as an issue per entry?

The paper, the ledger and the data are public:

- Paper: https://doi.org/10.5281/zenodo.25165899
- Ledger, rows and data files:
  https://github.com/luisrodolfomx/najera-aimath/tree/main/05-which-grh-ledger
- ORCID: https://orcid.org/0009-0008-7239-9969
 I would be glad to correct anything you find wrong before it goes out.

With thanks for the work you have put into this,

Luis Rodolfo Nájera Ramírez
www.luisrodolfo@gmail.com
