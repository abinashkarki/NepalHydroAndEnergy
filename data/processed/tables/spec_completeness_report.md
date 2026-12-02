# Specification completeness report

**137 projects** with spec data &mdash; 9 rich, 51 moderate, 71 thin, 6 empty.

## Rich projects (≥50% complete)

| Project | MW | % Complete |
|---------|----|-----------|
| middle-tamor | 73 | 62.9% |
| mugu-karnali-storage | 1902 | 60.0% |
| khimti-i | 60 | 57.1% |
| super-dordi-kha-hydropower-project | 54 | 57.1% |
| upper-trishuli-3b | 37 | 57.1% |
| upper-tamakoshi | 456 | 54.3% |
| arun-3 | 900 | 51.4% |
| dudhkoshi-storage | 670 | 51.4% |
| upper-arun | 1063.36 | 51.4% |

## Most under-populated fields

| Field | Section | Filled | Total |
|-------|---------|--------|-------|
| `pumped_storage_mw` | Storage | 0 | 137 |
| `environmental_release_m3s` | Output | 0 | 137 |
| `penstock_diameter_m` | Engineering | 2 | 137 |
| `concession_years` | Governance | 3 | 137 |
| `construction_start_year` | Schedule | 4 | 137 |
| `concession_type` | Governance | 6 | 137 |
| `tailrace_length_m` | Engineering | 8 | 137 |
| `penstock_length_m` | Engineering | 9 | 137 |
| `q_design` | Output | 10 | 137 |
| `dam_type` | Engineering | 13 | 137 |
| `total_storage_mcm` | Storage | 15 | 137 |
| `cost_per_mw_usd_m` | Financial | 16 | 137 |
| `underground_powerhouse` | Engineering | 17 | 137 |
| `effective_storage_mcm` | Storage | 17 | 137 |
| `dry_season_energy_gwh` | Output | 17 | 137 |

## Completeness by plant class

| Class | Pages | Expected fields | Average |
|-------|------:|----------------:|--------:|
| hydro-operating | 68 | 11 | 58.6% |
| hydro-pipeline | 46 | 11 | 28.1% |
| storage-candidate | 18 | 14 | 73.8% |
| storage-operating | 1 | 13 | 76.9% |

### hydro-operating

| Field | Filled | Total | Fill rate |
|-------|-------:|------:|----------:|
| `grid_connection_stated` | 18 | 68 | 26.5% |
| `generation_history` | 22 | 68 | 32.4% |
| `gross_head_m` | 27 | 68 | 39.7% |
| `design_discharge_m3s` | 30 | 68 | 44.1% |
| `annual_design_energy_gwh` | 33 | 68 | 48.5% |
| `turbine_type` | 36 | 68 | 52.9% |
| `num_units` | 37 | 68 | 54.4% |
| `ppa_row` | 47 | 68 | 69.1% |
| `cod_history` | 52 | 68 | 76.5% |
| `cod_year` | 68 | 68 | 100.0% |
| `developer` | 68 | 68 | 100.0% |

Weakest 10 pages:

| Page | MW | Score | Missing |
|------|---:|------:|---------|
| barahi-hydropower | 1.5 | 18.2% | generation_history, ppa_row, cod_history, grid_connection_stated, gross_head_m, design_discharge_m3s, num_units, turbine_type, annual_design_energy_gwh |
| super-mai | 7.8 | 18.2% | generation_history, ppa_row, cod_history, grid_connection_stated, gross_head_m, design_discharge_m3s, num_units, turbine_type, annual_design_energy_gwh |
| super-mai-a | 9.6 | 18.2% | generation_history, ppa_row, cod_history, grid_connection_stated, gross_head_m, design_discharge_m3s, num_units, turbine_type, annual_design_energy_gwh |
| bagmati-nadi | 32 | 36.4% | generation_history, grid_connection_stated, gross_head_m, design_discharge_m3s, num_units, turbine_type, annual_design_energy_gwh |
| dordi-khola | 27 | 36.4% | generation_history, grid_connection_stated, gross_head_m, design_discharge_m3s, num_units, turbine_type, annual_design_energy_gwh |
| kabeli-3 | 21.93 | 36.4% | generation_history, grid_connection_stated, gross_head_m, design_discharge_m3s, num_units, turbine_type, annual_design_energy_gwh |
| karuwa-seti | 32 | 36.4% | generation_history, grid_connection_stated, gross_head_m, design_discharge_m3s, num_units, turbine_type, annual_design_energy_gwh |
| lower-hewa | 22.1 | 36.4% | generation_history, grid_connection_stated, gross_head_m, design_discharge_m3s, num_units, turbine_type, annual_design_energy_gwh |
| lower-likhu | 28.1 | 36.4% | generation_history, grid_connection_stated, gross_head_m, design_discharge_m3s, num_units, turbine_type, annual_design_energy_gwh |
| lower-modi-khola | 20 | 36.4% | generation_history, grid_connection_stated, gross_head_m, design_discharge_m3s, num_units, turbine_type, annual_design_energy_gwh |

### hydro-pipeline

| Field | Filled | Total | Fill rate |
|-------|-------:|------:|----------:|
| `total_cost_usd_m` | 2 | 46 | 4.3% |
| `cod_target` | 3 | 46 | 6.5% |
| `gross_head_m` | 6 | 46 | 13.0% |
| `turbine_type` | 6 | 46 | 13.0% |
| `num_units` | 8 | 46 | 17.4% |
| `annual_design_energy_gwh` | 9 | 46 | 19.6% |
| `design_discharge_m3s` | 9 | 46 | 19.6% |
| `cost_revision` | 10 | 46 | 21.7% |
| `milestones` | 14 | 46 | 30.4% |
| `licence_expiry` | 32 | 46 | 69.6% |
| `developer` | 43 | 46 | 93.5% |

Weakest 10 pages:

| Page | MW | Score | Missing |
|------|---:|------:|---------|
| balephi | 23.52 | 0.0% | milestones, cost_revision, developer, licence_expiry, total_cost_usd_m, cod_target, gross_head_m, design_discharge_m3s, num_units, turbine_type, annual_design_energy_gwh |
| bheri-2 | 256 | 0.0% | milestones, cost_revision, developer, licence_expiry, total_cost_usd_m, cod_target, gross_head_m, design_discharge_m3s, num_units, turbine_type, annual_design_energy_gwh |
| bheri-4 | 300 | 0.0% | milestones, cost_revision, developer, licence_expiry, total_cost_usd_m, cod_target, gross_head_m, design_discharge_m3s, num_units, turbine_type, annual_design_energy_gwh |
| bheri-1 | 440 | 9.1% | milestones, cost_revision, licence_expiry, total_cost_usd_m, cod_target, gross_head_m, design_discharge_m3s, num_units, turbine_type, annual_design_energy_gwh |
| humla-karnali-1 | 235 | 9.1% | milestones, cost_revision, licence_expiry, total_cost_usd_m, cod_target, gross_head_m, design_discharge_m3s, num_units, turbine_type, annual_design_energy_gwh |
| humla-karnali-2 | 335 | 9.1% | milestones, cost_revision, licence_expiry, total_cost_usd_m, cod_target, gross_head_m, design_discharge_m3s, num_units, turbine_type, annual_design_energy_gwh |
| kimathanka-arun | 450 | 9.1% | milestones, cost_revision, licence_expiry, total_cost_usd_m, cod_target, gross_head_m, design_discharge_m3s, num_units, turbine_type, annual_design_energy_gwh |
| rasuwa-bhotekoshi | 120 | 9.1% | milestones, cost_revision, licence_expiry, total_cost_usd_m, cod_target, gross_head_m, design_discharge_m3s, num_units, turbine_type, annual_design_energy_gwh |
| super-trishuli | 100 | 9.1% | milestones, cost_revision, licence_expiry, total_cost_usd_m, cod_target, gross_head_m, design_discharge_m3s, num_units, turbine_type, annual_design_energy_gwh |
| surke-dudhkoshi | 350 | 9.1% | milestones, cost_revision, licence_expiry, total_cost_usd_m, cod_target, gross_head_m, design_discharge_m3s, num_units, turbine_type, annual_design_energy_gwh |

### storage-candidate

| Field | Filled | Total | Fill rate |
|-------|-------:|------:|----------:|
| `developer` | 7 | 18 | 38.9% |
| `inundation_area_km2` | 9 | 18 | 50.0% |
| `households_displaced` | 10 | 18 | 55.6% |
| `dry_energy_gwh` | 11 | 18 | 61.1% |
| `milestones` | 12 | 18 | 66.7% |
| `total_cost_usd_m` | 12 | 18 | 66.7% |
| `cost_revision` | 14 | 18 | 77.8% |
| `annual_energy_gwh` | 15 | 18 | 83.3% |
| `effective_storage_mcm` | 15 | 18 | 83.3% |
| `cost_basis` | 16 | 18 | 88.9% |
| `dam_height_m` | 16 | 18 | 88.9% |
| `downstream_system` | 16 | 18 | 88.9% |
| `ipsdp_rank_or_category` | 16 | 18 | 88.9% |
| `study_stage` | 17 | 18 | 94.4% |

Weakest 10 pages:

| Page | MW | Score | Missing |
|------|---:|------:|---------|
| lantang-khola-reservoir | 310 | 0.0% | annual_energy_gwh, dry_energy_gwh, effective_storage_mcm, total_cost_usd_m, cost_basis, inundation_area_km2, households_displaced, ipsdp_rank_or_category, downstream_system, study_stage, developer, milestones, cost_revision, dam_height_m |
| tamor-storage | 200 | 14.3% | annual_energy_gwh, dry_energy_gwh, effective_storage_mcm, total_cost_usd_m, cost_basis, inundation_area_km2, households_displaced, ipsdp_rank_or_category, downstream_system, milestones, cost_revision, dam_height_m |
| karnali-chisapani | 10800 | 42.9% | annual_energy_gwh, dry_energy_gwh, total_cost_usd_m, inundation_area_km2, households_displaced, developer, milestones, cost_revision |
| pancheshwar | 6720 | 64.3% | dry_energy_gwh, total_cost_usd_m, inundation_area_km2, households_displaced, milestones |
| west-seti | 750 | 64.3% | dry_energy_gwh, total_cost_usd_m, inundation_area_km2, households_displaced, cost_revision |
| budhigandaki | 1200 | 78.6% | dry_energy_gwh, inundation_area_km2, households_displaced |
| mugu-karnali-storage | 1902 | 78.6% | total_cost_usd_m, inundation_area_km2, households_displaced |
| tanahu-hydropower | 140 | 78.6% | dry_energy_gwh, inundation_area_km2, households_displaced |
| dudhkoshi-storage | 670 | 85.7% | effective_storage_mcm, inundation_area_km2 |
| kokhajor-1 | 111.5 | 85.7% | developer, milestones |

### storage-operating

| Field | Filled | Total | Fill rate |
|-------|-------:|------:|----------:|
| `cod_history` | 0 | 1 | 0.0% |
| `gross_head_m` | 0 | 1 | 0.0% |
| `ppa_row` | 0 | 1 | 0.0% |
| `annual_design_energy_gwh` | 1 | 1 | 100.0% |
| `cod_year` | 1 | 1 | 100.0% |
| `design_discharge_m3s` | 1 | 1 | 100.0% |
| `developer` | 1 | 1 | 100.0% |
| `effective_storage_mcm` | 1 | 1 | 100.0% |
| `generation_history` | 1 | 1 | 100.0% |
| `grid_connection_stated` | 1 | 1 | 100.0% |
| `num_units` | 1 | 1 | 100.0% |
| `total_storage_mcm` | 1 | 1 | 100.0% |
| `turbine_type` | 1 | 1 | 100.0% |

Weakest 1 pages:

| Page | MW | Score | Missing |
|------|---:|------:|---------|
| kulekhani-i | 60 | 76.9% | ppa_row, cod_history, gross_head_m |
