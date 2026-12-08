PYTHON ?= python3

.PHONY: glof-exposure plant-blocks plant-blocks-check wiki-index wiki-site validate serve figures test release-check release-record-check mcp deficit-model wiki-figures lead1-outputs wiki-build dashboard-build dashboard-check dashboard-serve

wiki-index:
	$(PYTHON) scripts/build_wiki_page_index.py
	$(PYTHON) scripts/build_wiki_page_meta.py
	$(PYTHON) scripts/build_backlinks.py
	$(PYTHON) scripts/build_wiki_fact_index.py
	$(PYTHON) scripts/build_claim_governance.py
	$(PYTHON) scripts/build_wiki_search_index.py
	@if $(PYTHON) -c 'import sentence_transformers' >/dev/null 2>&1; then \
		$(PYTHON) scripts/build_wiki_vector_index.py --local-files-only; \
	else \
		echo "INFO: keeping the shipped vector index (install requirements-search.txt to rebuild it)"; \
	fi

wiki-site:
	node scripts/build_wiki_site.js
	node scripts/build_wiki_site.js --check

validate:
	$(PYTHON) scripts/validate_repo.py
	$(PYTHON) scripts/check_source_used_by.py
	$(PYTHON) scripts/check_retired_claims.py
	$(PYTHON) scripts/assess_page_quality.py --check
	$(PYTHON) scripts/build_dataset_catalog.py --check
	$(PYTHON) scripts/build_explorer_tables.py --check
	git diff --check

PY_TESTS := \
	scripts.test_wiki_search_index \
	scripts.test_explorer_search_runtime \
	scripts.test_extract_pdf_images \
	scripts.test_explorer_performance \
	scripts.test_claim_integrity \
	scripts.test_source_used_by \
	tests.test_apply_doed_project_status_overlay \
	tests.test_benchmark_hydromap_coverage \
	tests.test_build_doed_hydropower_registry \
	tests.test_build_doed_missing_operating_projects \
	tests.test_build_doed_project_status_overlay \
	tests.test_build_tributary_maps_capacity_authority \
	tests.test_build_internal_dashboard \
	tests.test_spec_completeness_by_class \
	tests.test_static_site \
	tests.test_substation_specs \
	tests.test_geocode_infrastructure_assets \
	tests.test_rpgcl_georef \
	tests.test_hazard_register \
	tests.test_build_doed_nonhydro_registry \
	tests.test_enrich_solar_specs \
	tests.test_build_dataset_catalog \
	tests.test_siting_readiness \
	tests.test_nepse_hydro_performance \
	tests.test_refresh_official_registries \
	tests.test_validate_plant_headings \
	tests.test_voice_hygiene \
	tests.test_claim_diff \
	tests.test_render_plant_blocks \
	tests.test_gen_wiki_stubs \
	tests.test_bs_date \
	tests.test_storage_pipeline_datasets \
	tests.test_build_storage_comparison \
	tests.test_plant_performance_data \
	tests.test_listed_hydro_layer \
	tests.test_build_promised_vs_delivered \
	tests.test_project_binding_layers

test:
	$(PYTHON) -m unittest $(PY_TESTS)
	node tests/test_wiki_search_intents.js
	node tests/test_wiki_reader_metadata.js
	node tests/test_lalupate_stage_one.js
	node tests/test_internal_dashboard_runtime.js
	node tests/test_data_explorer.js

# Generated plant-page blocks (status, owner, grid, performance, timeline, blockers,
# hazards; solar specs). Dry-run by default; refresh blocks with WRITE=1:
#   make plant-blocks                       # dry-run summary over all plant pages
#   make plant-blocks WRITE=1               # refresh pages that already carry blocks
#   make plant-blocks WRITE=1 SCOPE=all     # also add blocks to every plant page
#   make plant-blocks WRITE=1 SCOPE=solar   # solar pages only
# Run it BEFORE `make wiki-index` (it edits wiki/pages; the index reads them).
# Re-derive glacial-lake -> downstream-plant links (needs gitignored HydroRIVERS under data/raw/maps/hydrorivers/;
# dry-run unless WRITE=1). Output columns: downstream_hydro_exposure, exposure_basis, exposure_source.
glof-exposure:
	$(PYTHON) scripts/derive_glof_downstream_exposure.py $(if $(WRITE),--write)

plant-blocks:
	$(PYTHON) scripts/render_plant_blocks.py $(if $(WRITE),--write --scope $(or $(SCOPE),managed)) $(if $(REPORT),--report $(REPORT))

plant-blocks-check:
	$(PYTHON) scripts/render_plant_blocks.py --check

release-check: plant-blocks-check wiki-index wiki-site validate test release-record-check
	$(PYTHON) scripts/build_internal_dashboard.py
	$(PYTHON) scripts/build_internal_dashboard.py --check
	$(PYTHON) scripts/check_generated_ownership.py

release-record-check:
	$(PYTHON) scripts/check_release_record.py

serve:
	./wiki/explorer/serve.sh 8765

mcp:
	$(PYTHON) scripts/wiki_mcp_server.py

figures:
	$(PYTHON) scripts/build_wiki_figures.py
	$(PYTHON) scripts/build_research_figures.py

wiki-figures:
	$(PYTHON) scripts/build_wiki_figures.py

lead1-outputs:
	$(PYTHON) scripts/build_lead1_trade_outputs.py

wiki-build: wiki-figures wiki-index

dashboard-build:
	$(PYTHON) scripts/build_internal_dashboard.py

dashboard-check:
	$(PYTHON) scripts/build_internal_dashboard.py --check
	$(PYTHON) -m unittest tests.test_build_internal_dashboard
	node tests/test_internal_dashboard_runtime.js

dashboard-serve: dashboard-build
	./internal/dashboard/serve.sh 8765

.PHONY: deficit-model
deficit-model: data/winter_deficit_model/solar_monthly_cf_profile.csv data/winter_deficit_model/storage_hydro_pipeline.csv
	$(PYTHON) scripts/build_winter_deficit_model.py --write --validate
