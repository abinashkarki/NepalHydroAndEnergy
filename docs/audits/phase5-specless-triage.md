# Phase 5.1 triage: project pages with no specs row

Date: 2026-12-01. Scope: the 37 hydro project pages in the Phase 5 list that still had no `data/project_specs.csv` row (the "44" in the plan counted solar pages, which belong to Phase 1, plus `sanima-mai`, which Phase 0 merged, and Kulekhani I/II/III, which have rows). Evidence: `data/processed/tables/doed_hydropower_registry.csv` and `doed_project_status_overlay.csv` (DoED snapshot 2026-07-02), page text.

## Counts

| Class | Pages | Action |
|---|---:|---|
| Umbrella / cascade | 3 | Specs row with `plant_class=umbrella`, capacity left blank (members already listed and linked on the page) |
| Real project | 34 | Specs row added |
| Duplicate | 0 | None found; every page maps to a distinct DoED licence or application record |

## Duplicate checks that came back negative

- `surke-dudhkoshi` (Summit Power, 188 MW application) vs `dudhkoshi-storage` (670 MW NEA storage scheme): different promoters, capacities and designs. The old alias `surke-dudhkoshi-hep` -> `dudhkoshi-storage` is left as is.
- `khani-khola-1` (Green Life Energy, 40 MW, rec 46) vs `khani-khola-dolakha` (Sasha Engineering, 30 MW, rec 092): separate licences.
- `super-mai` (7.8 MW) and `super-mai-a` (9.6 MW) vs `mai` (22 MW) and Upper Mai: separate operating records on the Mai Khola.
- `budhi-gandaki-kha`, `budhi-gandaki-prok-khola`, `upper-budhigandaki` vs `budhigandaki` (1,200 MW storage): separate upstream licences or applications.
- `trishuli-galchhi` (75 MW, Siddhakali/Api Power) vs DoED "Galchhi Trishuli" (36.94 MW survey application, Kamana Energy): different project.
- `kali-gandaki-kowan` matches the DoED record "Kaligandaki Koban"; the crosswalk row in `data/project_identity_aliases.csv` already records this.

## Triage table

Capacity is the legacy page/map value kept in `capacity_mw`; where DoED differs the DoED figure is in `source_note` (the repo's dual-value convention, see `data/capacity_authority_decisions.csv`).

| Slug | Class | DoED evidence | Status set | Notes |
|---|---|---|---|---|
| ankhu-khola | real | generation licence rec 184 | under-construction | Company name and construction status from the page's financial source only |
| balephi | real | generation licence (GLC) cancelled | cancelled | No holder recorded |
| barahi-hydropower | real | operating record rec 140 (Theule Khola HPP, 1.5 MW, COD 2018) | operating | The page's AD-penalty case stays an unverified research lead |
| bheri-1 | real | generation application rec 8997, 270 MW | survey | Page 440 MW vs DoED 270 MW |
| bheri-2 | real | GoN-reserved, under study | survey | No promoter |
| bheri-4 | real | survey licence cancelled | cancelled | Page said "survey" |
| budhi-gandaki-kha | real | generation licence rec 425 | pre-construction | Page said "survey" |
| budhi-gandaki-prok-khola | real | generation licence rec 465, 81 MW | pre-construction | Page 420 MW vs DoED 81 MW |
| durbang-myagdi-khola | real | generation licence rec 130 | pre-construction | |
| humla-karnali-1 | real | generation application rec 6019 | survey | |
| humla-karnali-2 | real | generation application rec 6020 | survey | |
| kabeli-a | real | generation licence rec 70 | pre-construction | Not on the DoED operating list |
| kali-gandaki-kowan | real | generation licence rec 167 (Kaligandaki Koban) | pre-construction | Page said under construction with no primary source |
| kali-gandaki-upper | real | survey licence rec 1541 | survey | |
| kasuwa-khola | real | generation licence rec 213 | pre-construction | |
| khani-khola-1 | real | generation licence rec 46 | pre-construction | |
| khani-khola-dolakha | real | generation licence rec 092 | pre-construction | |
| khare | real | generation licence rec 122 | pre-construction | |
| khimti-cascade | umbrella | n/a | operating | Members khimti-i, khimti-ii linked; three survey/construction members unlinked |
| kimathanka-arun | real | generation application rec 8701, 454 MW | survey | |
| lantang-khola-reservoir | real | generation application cancelled (GoN reserved) | cancelled | `storage-candidate`, type Storage from project name |
| likhu-cascade | umbrella | n/a | operating | Five linked members and Nupche Likhu |
| marsyangdi-besi | real | generation licence rec 206 | pre-construction | |
| super-mai | real | operating record rec 188, COD 2018 | operating | Page said "licensed, unverified" |
| super-mai-a | real | operating record rec 224, COD 2020 | operating | Page said "licensed, unverified" |
| super-nyadi-hydropower-project | real | generation licence rec 204 | pre-construction | |
| surke-dudhkoshi | real | generation application rec 5358, 188 MW | survey | Page 350 MW vs DoED 188 MW |
| tamakoshi-3 | real | survey licence rec 1271 (PRoR), T. Three Hydro | survey | Promoter changed from page's TBI Holding |
| tamor-storage | real | survey licence rec 666, NEA, expired 2074 BS | survey | `storage-candidate` |
| trishuli-cascade | umbrella | n/a | operating | Six linked members and unlinked survey projects |
| trishuli-galchhi | real | no DoED match | under-construction | PPA fields from page text |
| upper-budhigandaki | real | survey application cancelled | cancelled | |
| upper-khudi | real | generation licence rec 232 | pre-construction | |
| upper-lapche-khola | real | generation licence rec 182 | pre-construction | |
| upper-modi-a | real | generation licence rec 135 | pre-construction | |
| upper-myagdi | real | generation licence rec 119, 37 MW | pre-construction | Page 20 MW vs DoED 37 MW |
| upper-nyasim-khola | real | generation licence rec 176 | pre-construction | |

`pre-construction` here means a valid generation licence with no construction evidence in the repo; it is not a claim that works have started.
