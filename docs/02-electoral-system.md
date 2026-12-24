# Electoral system

Position at 24 December 2026. Source IDs refer to [SOURCES.md](SOURCES.md).

Most statute text below was read in third-party transcriptions, which may omit amendments. Every rule must be checked against the gazetted text before it is coded (G041). "Unverified" means exactly that.

## Core model

Every legislative district returns several seats. Seats go to parties first, then to candidates. Therefore:

- Seats are counted from allocations and members, never from district records.
- A candidate can win more votes than an elected candidate elsewhere and still lose.
- Party-only votes, candidate votes and party totals are separate figures.
- Allocation is calculated only to check the official determination, and never replaces it.
- Every rule carries the range of elections to which it applies.

## DPR and DPRD

### Voting

For 2024, a voter marks a party number or emblem, a candidate name, or both on the DPR and DPRD ballots (S011, Art 353(1)(b)). The statute does not state how each case is counted or what makes a ballot invalid; those rules are in KPU regulations not yet read. The 2024 candidate annex presents a party's total as its party-only votes plus its candidates' votes, and this held in every block a trial parser read correctly (S116). The governing regulation has not been read and the full annex has not been reconciled (G042).

### Rules by election

| Election | Threshold (national DPR votes) | Party seats | Candidates elected | Source |
|---|---|---|---|---|
| 1955 | none found | Quota = valid votes / seats; remainders pooled by combined lists | List rules, support thresholds | S025, Arts 37, 82-83 |
| 1971-1997 | none found | "Balanced representation"; formula set by government regulation, unread | List order (replacement rule read) | S024, Arts 23, 25 |
| 1999 | none for seats | Proportional; remainder votes counted at provincial level | Party leadership chose who filled remainder seats | S023 |
| 2004 | unverified | Quota (*BPP*) per district, then largest remainders; no pooling agreements | Candidates reaching the quota; otherwise list order | S022, Arts 105-107 |
| 2009 | 2.5%, DPR only | Multi-stage quota with provincial pooling of remainders | Most votes, after MK removed the 30% rule | S020, Arts 202-212; S017 |
| 2014 | 3.5% | Quota per district, then largest remainders | Most votes | S021, Arts 208-215 |
| 2019, 2024 | 4%, DPR only | Sainte-Laguë: divisors 1, 3, 5, 7 | Most votes | S011, Arts 414-422 |

Notes:

- **2014 and DPRD.** Art 208 of Law 8/2012 as transcribed applies 3.5% to the DPR and to regional councils. Search results report that MK 52/PUU-X/2012 limited it to the DPR (S039, discovered only). Treat the DPR application as settled and the DPRD application as **unverified** (G043).
- **2029.** MK 116/PUU-XXI/2023 keeps the 4% figure valid for 2024 and requires reformulation for 2029 (S014). No new figure was found to be enacted. The 4% rule must not be carried forward to 2029.
- **Ties.** The 2019 and 2024 statute gives no tie-break for equal quotients or equal personal votes (S011, Arts 420, 422). None arose at the last seat in the 2024 DPR reconciliation. The verifier must report a tie, not resolve it (G044).
- **2009.** The text of Art 205(4) is truncated in the copy read.

### Threshold (2019 and 2024)

Parties below 4% of national valid DPR votes are excluded from DPR allocation in every district, however strong locally (S011, Arts 414(1), 415(1)). All parties still count for DPRD seats (Art 414(2)). Results must show both the votes of excluded parties and the fact of exclusion.

### District size

DPR districts return 3 to 10 seats under Art 187(2) (S011). Sizes in 2024 ranged from 3 to 10 and total 580 (see [10-dpr-2024-reference.md](10-dpr-2024-reference.md)). The DPR grew from 575 to 580 seats through Government Regulation in Lieu of Law 1/2022, made law by Law 7/2023 (S012, S141). DPRD size limits for current elections are unread.

## Presidential elections

- One national constituency (S011, Art 168(1)).
- A first-round win needs more than 50% of valid votes and at least 20% in each province across more than half of the provinces (S010, Art 6A(3); S011, Art 416). Otherwise the two leading pairs go to a second round.
- With only two pairs, the distribution failure does not force a second round (MK 50/PUU-XII/2014, S018).
- Art 416 provides further rules for ties based on the spread of votes.
- **Nomination threshold.** Art 222 required 20% of DPR seats or 25% of votes. MK 62/PUU-XXII/2024, pronounced 2 January 2025, held it unconstitutional (S015). It applied to 2019 and 2024 and does not apply afterwards. Replacement rules depend on the pending bill.

Provincial vote shares are therefore required data, not only map decoration. The number of provinces at each election determines "more than half".

## DPD

- Multi-member district: each province is a district returning four members (S011, Arts 168(3), 196, 197).
- A voter chooses one candidate (Art 353(1)(c)).
- The four with most votes are elected; a tie for fourth goes to the wider spread across regencies and cities; fifth to eighth are reserves (Art 423).
- Law 10/2008 had the same structure for 2009 (S020, Art 215). The 2004 and 2014 articles are unread.

## Regional heads (Pilkada)

Pairs are elected. The winning rule changed repeatedly:

| Applies from | Rule | Source |
|---|---|---|
| 2005 | Over 50%, otherwise over 25% with the most votes, otherwise a runoff | S026, Art 107 |
| 2008 | Threshold raised from 25% to 30% | S027 |
| Early 2015 text | Over 30% wins, otherwise a runoff won with over 50% | S028, Arts 107, 109 |
| Late 2015 amendment onwards | Most votes wins; no runoff | S029 |

Which text governed each poll must be fixed from the law in force at its stage dates.

- **Single pair.** The ballot offers the pair or a blank column (*kotak kosong*). The pair must exceed 50%; otherwise the election is held again and an acting head (*penjabat*) is appointed meanwhile (S019; S030, Arts 54C, 54D, 107, 109). The blank column is a ballot choice, not a candidate.
- **Aceh.** The Independent Election Commission (KIP) runs elections; local parties may nominate, and independents need support from 3% of the population (S032). Exact winning rule under Aceh law is unread.
- **Yogyakarta.** The governor must be the reigning Sultan and the deputy the reigning Paku Alam (S033, Art 18). The provincial head is not directly elected, so the absence of a contest is "not applicable", not missing data.
- **Jakarta.** The governor needs over 50%, with a runoff (S034, Art 10; noisy text). Mayors and regents within Jakarta are not elected (unverified, G045).
- **Papua.** Reports of the *noken* or *ikat* system, in which community-based voting was accepted in parts of highland Papua, and special rules under Special Autonomy, have not been verified from primary text (G046). The atlas must not describe them until they are.

## Scheduling after MK 135/PUU-XXII/2024

The Court held that national elections (DPR, DPD, President and Vice President) are to be followed, between two and two and a half years after the DPR, DPD and President take office, by elections for DPRD and regional heads (S016). The operative words do not state the year; the common statement that separation starts in 2029 follows from the ordinary cycle. Implementing legislation was not enacted at the research date.

## Replacements and repeat polls

See [01-electoral-history.md](01-electoral-history.md#replacements-and-repeat-polls). The data model keeps these as separate dated records:

1. calculated allocation (verification only);
2. official determination by the KPU, with any amendment;
3. members sworn in;
4. interim replacements (PAW).

Candidate replacement before swearing-in (Art 426) is distinct from PAW.

## Consequences for the atlas

| Rule | Data model | Validation | Display |
|---|---|---|---|
| Multi-member districts | Seats per district; allocation per party | Allocations sum to magnitude and to the chamber total | Show every seat, not a single district colour |
| Open list | Party-only, candidate and total votes separately | Total reconciles where the composition rule is verified | Never add party totals to candidate votes |
| Parties before candidates | Elected flag from the official determination | Flag, do not "fix", candidates elected below another's votes | Explain within-party ranking |
| Threshold | National eligibility per party per election | Excluded parties hold no DPR seats | Mark excluded parties |
| Changing methods | Versioned rule records with election ranges | A method outside its range is an error | State the method on each election page |
| Presidential distribution | Votes by province | Recheck the 50% and 20% tests | Show both tests |
| DPD | Candidate votes only, four seats | No party fields | No party colouring |
| Single-pair Pilkada | Blank column as a ballot option | Winner requires over 50% | Show the blank column distinctly |
| Special regions | Office "not elected" | Not counted as missing | Explain why |
| PAW | Separate membership events | Never overwrite election results | Show as later changes |
