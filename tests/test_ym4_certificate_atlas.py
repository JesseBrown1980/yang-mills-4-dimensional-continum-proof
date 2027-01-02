#!/usr/bin/env python3
"""Independent, integer-only source and scope check of the 4D certificate atlas.

The atlas is a sourced index, not a substitute for theorem/checker receipts.
The external Anaxia one-cube rational controls are recomputed from exact
integers, with no finite-to-continuum promotion.
"""
from pathlib import Path


def require(flag, name):
    if not flag:
        raise ValueError(name)


def rat(n, d=1):
    require(d > 0, "invalid_rational_denominator")
    return n, d


def radd(a, b):
    return rat(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rneg(a):
    return rat(-a[0], a[1])


def rsub(a, b):
    return radd(a, rneg(b))


def rmul(a, b):
    return rat(a[0] * b[0], a[1] * b[1])


def rdiv(a, b):
    require(b[0] != 0, "zero_rational_divisor")
    require(b[0] > 0, "negative_rational_divisor")
    return rat(a[0] * b[1], a[1] * b[0])


def rlt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def req(a, b):
    return a[0] * b[1] == b[0] * a[1]


def rpower(a, n):
    require(n >= 0, "negative_rational_power")
    out = rat(1)
    for _ in range(n):
        out = rmul(out, a)
    return out


def intfactorial(n):
    require(n >= 0, "negative_factorial")
    out = 1
    for k in range(1, n + 1):
        out *= k
    return out


def exp_envelope(y, degree):
    require(degree >= 0, "negative_series_degree")
    require(rlt(rat(0), y), "nonpositive_series_argument")
    require(rlt(y, rat(degree + 2)), "invalid_remainder_radius")
    series = rat(0)
    for k in range(degree + 1):
        series = radd(series, rdiv(rpower(y, k), rat(intfactorial(k))))
    nextterm = rdiv(rpower(y, degree + 1),
                    rat(intfactorial(degree + 1)))
    ratio = rdiv(y, rat(degree + 2))
    upper = radd(series, rdiv(nextterm, rsub(rat(1), ratio)))
    return series, upper


def external_one_cube_exact_rational():
    # Independent exact-rational reproduction of a PUBLIC finite-constants-only
    # script, source-pinned at anaxia-research/4Y-M main 2026-11-19.
    # This cannot establish a 4D Wilson physical first spectral weight.
    x = rat(1, 8192)
    purity = rsub(rsub(rmul(rat(2), x),
                       rmul(rat(3), rmul(x, x))), rat(1, 4097))
    require(req(purity, rat(4093, 274945015808)), "external_purity")
    require(64 * 252 < 127 * 127, "external_discriminant")
    require(not rlt(rat(127, 126), rat(252, 251)),
            "external_fraction_order")
    _, upper = exp_envelope(rat(64, 4160), 4)
    lower, _ = exp_envelope(rat(64, 4159), 4)
    require(rlt(rmul(rat(4160), rpower(rsub(upper, rat(1)), 2)),
                rat(99991, 100000)), "external_fixed_point_upper")
    require(rlt(rat(50007, 50000),
                rmul(rat(4159), rpower(rsub(lower, rat(1)), 2))),
            "external_fixed_point_lower")
    _, mass_upper = exp_envelope(rat(677, 1000), 8)
    require(rlt(mass_upper, rat(246, 125)),
            "external_mass_finite_constant")
    require(rlt(rat(246, 125), rat(63, 32)),
            "external_mass_comparison")
    print("ATLAS4D_EXTERNAL|source=ANAXIA_4Y_M_SINGLE_CUBE"
          "|mode=EXACT_INTEGER_REPLAY|finite_constants=PASS"
          "|4D_WILSON_WEIGHT=NOT_DERIVED|continuum_mass_gap=OPEN|json=0")


VOL14_DRAFT_CHECKED = (
    "YM4-VOL14-A", "YM4-VOL14-C", "YM4-VOL14-D1", "YM4-VOL14-D2",
    "YM4-VOL14-D2S", "YM4-VOL14-D3A", "YM4-VOL14-D3B", "YM4-VOL14-D3C",
    "YM4-VOL14-D3D", "YM4-VOL14-D3E", "YM4-VOL14-D3F", "YM4-VOL14-D3G",
    "YM4-VOL14-D3H", "YM4-VOL14-D3I", "YM4-VOL14-D3K", "YM4-VOL14-D3O",
    "YM4-VOL14-D3P", "YM4-VOL14-D3L", "YM4-VOL14-D3M", "YM4-VOL14-D3Q")
VOL14_NODES = VOL14_DRAFT_CHECKED + ("YM4-VOL14-D3N",)
VOL14_SOURCES = (
    "NOTE-YM4-VOL14-GAUSSIAN-BLOCKING-20261124.md",
    "NOTE-YM4-VOL14C-SYMMETRIC-PATH-BLOCKING-20261124.md",
    "NOTE-YM4-VOL14D1-TREE-GAUGE-20261124.md",
    "NOTE-YM4-VOL14D2-WEIGHTED-LOCALITY-20261125.md",
    "NOTE-YM4-VOL14D2S-SIGNED-SQUARE-CERTIFICATES-20261203.md",
    "NOTE-YM4-VOL14D3L-COVARIANT-LOCALITY-20261129.md",
    "NOTE-YM4-VOL14D3M-FACE-FACTOR-20261129.md",
    "NOTE-YM4-VOL14D3N-RELATIVE-FLOOR-TRANSFER-20261203.md",
    "YM4-VOL14D2S-SIGNED-SQUARE-CERTIFICATES-20261203.hbp",
    "YM4-VOL14D3N-RELATIVE-FLOOR-TRANSFER-20261203.hbp",
    "ym4_vol14d2s_signed_square_floor.py",
    "ym4_vol14d3n_relative_floor_transfer.py",
    "38-TRANSPORTED-SQUARE-CORRECTIONS-AND-RESIDUAL-GAUGE-2026-12-03.md",
    "NOTE-YM4-VOL14D3I-CHARGED-INERTIA-20261205.md",
    "EXPECTED-YM4-VOL14D3I-CHARGED-INERTIA-20261205.hbp",
    "ym4_vol14d3i_charged_inertia.py",
    "ym4_vol14d3i_fan_in.py",
    "39-TORUS-MODE-TRANSPORTED-CORRECTIONS-2026-12-05.md",
    "41-ADVERSARIAL-TEST-OF-TRANSPORTED-TORUS-CORRECTIONS-2026-12-05.md",
    "42-REFITTING-SHARED-CORRECTIONS-WITH-SMOOTH-FIELDS-2026-12-05.md",
    "NOTE-YM4-VOL14D3K-FIXTURE-SQUARE-FLOOR-20261206.md",
    "EXPECTED-YM4-VOL14D3K-FIXTURE-SQUARE-FLOOR-20261206.hbp",
    "ym4_vol14d3k_fixture_square_floor.py",
    "NOTE-YM4-VOL14D3O-FIXTURE-HAUG-FLOOR-20261206.md",
    "EXPECTED-YM4-VOL14D3O-FIXTURE-HAUG-FLOOR-20261206.hbp",
    "ym4_vol14d3o_fixture_haug_floor.py",
    "44-H-AUG-SQUARE-PIECES-AT-THE-D3F-FIXTURES-2026-12-06.md",
    "NOTE-YM4-VOL14D3P-NONABELIAN-HAUG-FLOOR-20261208.md",
    "EXPECTED-YM4-VOL14D3P-NONABELIAN-HAUG-FLOOR-20261208.hbp",
    "DATA-YM4-VOL14D3P-RULE-T21-20-20261208.txt.gz",
    "FIXTURE-YM4-VOL14D3P-GOPT-V4-RATIONAL-20261208.txt",
    "ym4_vol14d3p_nonabelian_haug_floor.py",
    "ym4_vol14d3p_cholesky.rs",
    "46-H-AUG-AT-NON-ABELIAN-MINIMIZERS-2026-12-07.md",
    "47-SHARE-DRIVEN-CORRECTION-RULE-2026-12-08.md",
    "48-SHARE-RULE-CLOSES-AT-GOPT-V4-AND-D3P-2026-12-08.md",
)
DECEMBER_19_INTERNAL = (
    "YM4-HARM-LOWER", "YM4-HARM-UPPER", "YM4-HARM-FAMILY-NOGO",
    "YM4-HARM-PLANE-BRACKET", "YM4-HARM-EXTRA-AXIS", "YM4-HARM-CURL-MIN",
    "YM4-HARM-SYM-SPECTRUM", "YM4-HARM-REGIONS", "YM4-HARM-GRAM",
    "YM4-VOL14-D3Q", "YM4-CIPC-STAT", "YM4-SLAB-15", "YM4-WSHELL-15")
DECEMBER_19_EXTERNAL = (
    "EXT-SZZ-STRONG", "EXT-SHEN-ANISO", "EXT-TRG-ROADMAP",
    "EXT-FINITE-TORUS-BOUND")
# December 20: the harmonic bracket in the block-local Coulomb slice. Slice-
# specific single-scale evidence on GitRAM 3; it does not close YM4-27S.
DECEMBER_20_INTERNAL = ("YM4-HARM-COUL-LOWER", "YM4-HARM-COUL-UPPER")
# December 21: imported strong-end certificates (repository CI replay) and the
# four-corner averaged harmonic form in the Coulomb slice. Strong coupling and
# single-scale evidence only; none of them closes YM4-27S, Q07, Q08 or Q10.
DECEMBER_21_INTERNAL = ("YM4-STRONG-R0", "YM4-STRONG-R1", "YM4-HARM-COUL-AVG")
# December 22: the strong-end chain to beta <= 17/50 and the signed-time lattice
# transfer bound at fixed spacing. Strong coupling only; none of them closes
# YM4-27S, YM4-27, Q07, Q08 or Q10.
DECEMBER_22_INTERNAL = ("YM4-STRONG-R2", "YM4-STRONG-R69", "YM4-STRONG-R3",
                        "YM4-STRONG-R72", "YM4-TRANSFER-R72", "YM4-FRAME-L2")
# December 23: Review 75. The special periodic model is a separate class: it is not
# homogeneous Yang-Mills at any coupling, its scope says so first, and no node outside
# the class may depend on it. The other two nodes concern the homogeneous action.
# Review 76 adds models A and B to that class; its wall calculation is a local
# diagnostic and has no node.
SPECIAL_PERIODIC_PREFIX = "YM4-PERIODIC-"
SPECIAL_PERIODIC_SCOPE = "SPECIAL PERIODIC MODEL, not homogeneous Yang-Mills"
DECEMBER_23_INTERNAL = ("YM4-PERIODIC-R75", "YM4-FRAME-L2-R75", "YM4-CURVATURE-R75",
                        "YM4-PERIODIC-R76", "YM4-BOX-R82", "YM4-BOX-R85",
                        "YM4-BOX-R88", "YM4-BOX-R90", "YM4-BOX-R91", "YM4-BOX-R93")
# Reviews 82, 85, 88, 90, 91 and 93: a proof candidate has exact numbers and a written proof by an AI.
# Its scope says PROOF CANDIDATE first, only another proof candidate may depend on it, and
# it does not move the checked homogeneous range by itself. On 29 December 2026 the owner moved
# that range from 17/50 to 93/100 on his own check of Reviews 82 and 132; the summary line has to
# say who moved it, on what ground, and that there is no outside review. A second AI reviewer
# re-derived Reviews 82 and 85; the owner has read Reviews 82, 85, 93 and 132.
# Reviews 88, 90, 91 and 93 were each read by a separate AI agent on 29 December 2026; one found a
# false sentence in the proof of Review 88, and the scope has to say so. No external review exists. Review 132 reaches 93/100, the largest range known to this project on 29 December
# 2026; its summary line has to say that no record is claimed. A second AI reader found two errors
# in it, repaired since; the owner checked the repaired version. Both have to be said.
# Review 136 (30 December 2026) reaches 95/100 with one more lemma. It has a second AI reader and no
# human review, so its scope and summary line have to say that the checked range stays at 93/100.
PROOF_CANDIDATES = ("YM4-BOX-R82", "YM4-BOX-R85", "YM4-BOX-R88", "YM4-BOX-R90",
                    "YM4-BOX-R91", "YM4-BOX-R93", "YM4-BOX-R132", "YM4-BOX-R136")
# Reviews 128 to 131 and 133 to 135: one blocking step on the block-local Coulomb slice at small angles. Written
# proofs read by a second AI. None of them closes YM4-27S, whose target angle is 1/30. The reader
# of Review 131 found a false estimate in its first version; the summary line has to say so.
# On 30 December 2026 the owner took angle 1/36 with floor 1/10 as the working milestone; the target
# of YM4-27S stays 1/30, and the summary line has to say both.
COULOMB_FLOOR = ("YM4-COULOMB-R128", "YM4-FLOOR-R129", "YM4-ANGLE-R130", "YM4-FORTIETH-R131",
                 "YM4-THIRTY-FOURTH-R133", "YM4-THIRTY-SIXTH-R134", "YM4-THIRTY-THIRD-R135")
# Review 89: an implication whose hypothesis is OPEN. It is CONDITIONAL, says so first, uses
# no proof candidate, and no node may depend on it.
CONDITIONAL_BRIDGE = "YM4-BRIDGE-R89"
# Review 94: a second conditional note, in the same lane. It says CONDITIONAL first, proves no case
# of the hypothesis, and no node may depend on it either.
CONDITIONAL_LANDING = "YM4-LANDING-R94"
# Reviews 96 to 110: the chain that bounds and then computes the error of a blocked action.
# Its nodes depend on one another, and YM4-CLOSE-R110 depends on YM4-27, the open root its
# single hypothesis is. Nothing outside the chain may depend on any of them.
REVIEW_CHAIN = frozenset((
    "YM4-MATRIX-R96", "YM4-LANDING-COST-R97", "YM4-LAWS-R98", "YM4-CORRECTION-R99",
    "YM4-MODEL-R100", "YM4-BOUND-R101", "YM4-TIGHT-R102", "YM4-SHARP-R103",
    "YM4-WEAKER-R104", "YM4-CLUSTER-R105", "YM4-LEVELS-R106", "YM4-CHARS-R107",
    "YM4-BLOCK-R108", "YM4-FOUR-R109", "YM4-CLOSE-R110", "YM4-SHARP-R111", "YM4-CORRECT-R112", "YM4-CONTROLS-R113", "YM4-REPAIRS-R114", "YM4-BLIND-R115", "YM4-BUDGET-R116", "YM4-STALE-R117",
    "YM4-BAND-R118", "YM4-CHAIN-R119", "YM4-VOLUME-R120", "YM4-LEDGER-R121", "YM4-TAIL-R122", "YM4-ROUTES-R123", "YM4-WINDOW-R124", "YM4-CORE-R125",
    "YM4-DISK-R126", "YM4-WHOLE-R127"))
PROOF_CANDIDATE_SCOPE = "PROOF CANDIDATE: homogeneous SU(2) Wilson action"
# December 5 rebaseline of the eleven subgates after the external existence
# assessment: existence is imported (not proved here), the mass gap stays OPEN.
GATE_STATUS = {
    "YM4-Q01": "OPEN", "YM4-Q02": "OPEN", "YM4-Q03": "OPEN",
    "YM4-Q04": "OPEN", "YM4-Q05": "OPEN", "YM4-Q06": "OPEN",
    "YM4-Q07": "OPEN", "YM4-Q08": "OPEN", "YM4-Q09": "EXTERNAL",
    "YM4-Q10": "OPEN", "YM4-Q11": "RETIRED"}


def well_formed_markup(text):
    # Every '<' opens a tag and every '&' opens an entity; otherwise the
    # standalone SVG stops parsing as XML (bare '<=' broke it 2026-11-22).
    i = text.find("<")
    while i >= 0:
        require(i + 1 < len(text) and (text[i + 1].isalpha()
                                       or text[i + 1] in "/!?"),
                "bare_less_than_in_markup")
        i = text.find("<", i + 1)
    i = text.find("&")
    while i >= 0:
        j = text.find(";", i)
        name = text[i + 1:j] if j > i else ""
        require(name in ("amp", "lt", "gt", "quot", "apos")
                or (name.startswith("#") and name[1:].isdigit()),
                "bare_ampersand_in_markup")
        i = text.find("&", i + 1)


def hbp_nodes(text):
    rows = {}
    for line in text.splitlines():
        if not line.startswith("NODE|"):
            continue
        fields = {}
        for part in line.split("|")[1:]:
            if "=" in part:
                key, value = part.split("=", 1)
                fields[key] = value
        uid = fields.get("id", "")
        require(uid and uid not in rows, "duplicate_or_blank_node")
        require(fields.get("source", "").startswith("https://"),
                "unsourced_proof_node")
        require(fields.get("status", "") in (
            "FINITE_PASS", "DRAFT_CHECKED", "CONDITIONAL", "OPEN",
            "HOLD", "FINITE_S3", "EXTERNAL", "CANDIDATE", "RETIRED"),
            "invalid_proof_status")
        rows[uid] = fields
    require(len(rows) == 234, "atlas_expected_nodes")
    for uid, row in rows.items():
        dependencies = row.get("dependencies", "NONE")
        for dep in dependencies.split(","):
            require(dep == "NONE" or dep in rows,
                    "unknown_dependency_" + uid)
        if uid.startswith("YM4-Q"):
            require(row["status"] == GATE_STATUS.get(uid), "missing_open_scope")
        if row["status"] == "RETIRED":
            require(uid == "YM4-Q11", "only_the_finite_S3_map_is_retired")
        if row["status"] == "EXTERNAL" and uid.startswith("YM4-"):
            require("JesseBrown1980" not in row["source"],
                    "external_import_must_cite_the_outside_source")
        if row["status"] == "FINITE_S3":
            require("Finite-universe-Yang-mills" in row["source"],
                    "wrong_group_for_finite_certificate")
        if row["status"] == "CANDIDATE":
            require(uid.startswith("EXT-"), "external_source_id_required")
            require("github.com/" in row["source"]
                    or "arxiv.org/" in row["source"]
                    or "hexagonmath.org/" in row["source"]
                    or "doi.org/" in row["source"],
                    "unsupported_external_proof_promotion")
            if "/blob/" in row["source"]:
                require("/blob/main/" not in row["source"],
                        "external_candidate_must_pin_commit")
    require(sum(1 for uid in rows if uid.startswith("YM4-Q")) == 11,
            "open_subgates_missing")
    require(sum(1 for v in rows.values()
                if v["status"] == "CANDIDATE") == 25,
            "external_search_node_mismatch")
    require(rows["YM4-WG09-ORDER"]["status"] == "FINITE_PASS",
            "fixed_L2_WG09_order_not_accepted")
    require(rows["YM4-VOL01"]["status"] == "DRAFT_CHECKED",
            "volume_uniform_status_promoted_without_proof")
    require(rows["YM4-WG09-ORBIT"]["status"] == "FINITE_PASS"
            and rows["YM4-WG09-HAAR"]["status"] == "FINITE_PASS"
            and rows["YM4-WG09-SPIN"]["status"] == "FINITE_PASS",
            "missing_original_Haar_and_spin_evidence")
    require(rows["YM4-VOL03"]["status"] == "DRAFT_CHECKED",
            "local_cube_not_final_global_gap")
    require(rows["YM4-VOL05"]["status"] == "CONDITIONAL",
            "published_Dobrushin_and_transfer_not_independently_formalized")
    require(rows["YM4-VOL05-GEOM"]["status"] == "FINITE_PASS",
            "VOL05_rational_geometry_check_missing")
    require(rows["YM4-VOL06"]["status"] == "CONDITIONAL",
            "VOL06_external_analytic_acceptance_required")
    require(rows["YM4-VOL06-GEOM"]["status"] == "DRAFT_CHECKED",
            "VOL06_geometry_replay_not_full_analytic_signoff")
    require(rows["YM4-VOL06-AUDIT"]["status"] == "DRAFT_CHECKED",
            "VOL06_analytic_audit_premature_promotion")
    require(rows["YM4-VOL07"]["status"] == "CONDITIONAL",
            "VOL07_conditional_cube_gate_premature_promotion")
    require(rows["YM4-VOL07-RATE"]["status"] == "DRAFT_CHECKED",
            "VOL07_integer_rate_model_not_SU2_weak_coupling")
    for uid in ("YM4-VOL08", "YM4-VOL08-TV", "YM4-VOL08-AUDIT"):
        require(rows[uid]["status"] == "DRAFT_CHECKED",
                "VOL08_local_star_premature_continuum_promotion_" + uid)
    for uid in ("YM4-VOL09", "YM4-VOL09-AUDIT"):
        require(rows[uid]["status"] == "DRAFT_CHECKED",
                "VOL09_periodic_marginal_must_not_be_promoted_to_cube_" + uid)
    require(rows["YM4-VOL10-BOX"]["status"] == "DRAFT_CHECKED",
            "VOL10_finite_box_marginal_not_physical_cube")
    require(rows["YM4-VOL10-ISLAND"]["status"] == "CONDITIONAL",
            "VOL10_conditional_cluster_rho_unproved")
    require(rows["YM4-VOL10-AUDIT"]["status"] == "DRAFT_CHECKED",
            "VOL10_audit_not_external_peer_signoff")
    for uid in ("YM4-VOL11-HAAR", "YM4-VOL11-JOINT", "YM4-VOL11-AUDIT"):
        require(rows[uid]["status"] == "DRAFT_CHECKED",
                "VOL11_original_SU2_good_exterior_premature_promotion_" + uid)
    require(rows["YM4-VOL04"]["status"] == "DRAFT_CHECKED",
            "VOL04_fourth_coefficient_promoted_as_full_gap")
    require(rows["YM4-VOL04-AUDIT"]["status"] == "FINITE_PASS",
            "VOL04_independent_parity_audit_missing")
    require(rows["EXT-NS-CELL"]["status"] == "EXTERNAL",
            "external_fluid_not_original_SU2_proof")
    require(rows["YM4-Q10"]["status"] == "OPEN",
            "continuum_gap_must_remain_open")
    require(rows["YM4-29"]["status"] == "EXTERNAL"
            and rows["EXT-OPENAI-LEAN"]["status"] == "EXTERNAL"
            and "yang-mills-group/YM/blob/" in rows["YM4-29"]["source"]
            and "/blob/main/" not in rows["YM4-29"]["source"],
            "existence_import_must_be_external_and_pinned")
    require(rows["YM4-27S"]["status"] == "OPEN"
            and rows["YM4-28"]["status"] == "OPEN"
            and rows["YM4-27"]["status"] == "OPEN",
            "single_step_and_multiscale_RG_remain_OPEN")
    for uid in VOL14_DRAFT_CHECKED:
        require(rows[uid]["status"] == "DRAFT_CHECKED",
                "VOL14_single_scale_result_premature_promotion_" + uid)
    require(rows["YM4-VOL14-D3N"]["status"] == "CONDITIONAL",
            "VOL14_D3N_uniform_relative_floor_is_OPEN")
    # December 19 reconciliation: the harmonic coefficient bracket and the
    # December 14-15 lanes are single-scale or candidate-level evidence; none
    # of them closes YM4-27S, and the new outside sources stay CANDIDATE.
    for uid in DECEMBER_19_INTERNAL:
        require(rows[uid]["status"] == "DRAFT_CHECKED",
                "december_19_node_premature_promotion_" + uid)
    for uid in DECEMBER_19_EXTERNAL:
        require(rows[uid]["status"] == "CANDIDATE",
                "december_19_outside_source_not_candidate_" + uid)
    require("C_h_upper=11" in text and "YM4_27S=OPEN" in text,
            "harmonic_bracket_summary_missing")
    for uid in DECEMBER_20_INTERNAL:
        require(rows[uid]["status"] == "DRAFT_CHECKED",
                "december_20_node_premature_promotion_" + uid)
    require("C_h_coulomb=4.46813_to_5" in text
            and "chain_in_slice=OPEN" in text,
            "coulomb_slice_bracket_summary_missing")
    for uid in DECEMBER_21_INTERNAL:
        require(rows[uid]["status"] == "DRAFT_CHECKED",
                "december_21_node_premature_promotion_" + uid)
    require("rank1=exact_quarter_decimation_beta_le_23/125" in text
            and "crossover=OPEN" in text and "continuum_mass_gap=OPEN" in text,
            "strong_end_summary_missing")
    require("C_h_avg=4.1442992_to_22/5" in text
            and "independent_colours=YES" in text,
            "coulomb_average_summary_missing")
    for uid in DECEMBER_22_INTERNAL:
        require(rows[uid]["status"] == "DRAFT_CHECKED",
                "december_22_node_premature_promotion_" + uid)
    require("revised=beta_le_17/50" in text
            and "transfer=m_lat_ge_log_z_fixed_spacing" in text
            and "crossover_beta=5/2_OPEN" in text
            and "continuum_mass_gap=OPEN|json=0" in text,
            "strong_end_chain_summary_missing")
    for uid in DECEMBER_23_INTERNAL:
        require(rows[uid]["status"] == "DRAFT_CHECKED",
                "december_23_node_premature_promotion_" + uid)
    periodic = [uid for uid in rows if uid.startswith(SPECIAL_PERIODIC_PREFIX)]
    require(periodic, "special_periodic_model_missing")
    for uid, row in rows.items():
        inside = uid in periodic
        require(row.get("scope", "").startswith(SPECIAL_PERIODIC_SCOPE) == inside,
                "special_periodic_model_scope_" + uid)
        leaks = [d for d in row.get("dependencies", "NONE").split(",")
                 if d.startswith(SPECIAL_PERIODIC_PREFIX)]
        require(inside or not leaks,
                "homogeneous_node_depends_on_periodic_model_" + uid)
    require("SPECIAL_PERIODIC_MODEL|date=2026-12-23|class=SEPARATE"
            "|homogeneous_yang_mills=NO" in text
            and "homogeneous_record=17/50_UNCHANGED" in text
            and "homogeneous_beta_5/2=OPEN" in text,
            "special_periodic_model_summary_missing")
    require("SPECIAL_PERIODIC_MODEL_R76|date=2026-12-23|class=SEPARATE"
            "|homogeneous_yang_mills=NO" in text
            and "REVIEW76_WALL|date=2026-12-23|class=LOCAL_DIAGNOSTIC|node=NONE" in text
            and "bound_over_exteriors=NO" in text,
            "review_76_summary_missing")
    # Reviews 96 to 110 form one chain. Each is self-checked by its AI author with no second
    # reviewer, so the chain must stay CONTAINED: its nodes may depend on one another and on an
    # open node, which is what lets the atlas carry the argument its notes describe, but NOTHING
    # OUTSIDE THE CHAIN MAY DEPEND ON ANY OF THEM. That replaces fifteen separate leaf rules and
    # is strictly stronger than them taken together, because it also forbids a future node from
    # quietly resting on the chain.
    for uid, row in rows.items():
        if uid in REVIEW_CHAIN:
            continue
        require(not any(d in REVIEW_CHAIN
                        for d in row.get("dependencies", "NONE").split(",")),
                "node_outside_the_review_chain_depends_on_it_" + uid)
    require(all(uid in rows for uid in REVIEW_CHAIN), "review_chain_node_missing")
    require(rows["YM4-CLOSE-R110"]["dependencies"].split(",")[-1] == "YM4-27",
            "the_chain_does_not_terminate_on_the_open_root")

    for uid, row in rows.items():
        inside = uid in PROOF_CANDIDATES
        require(row.get("scope", "").startswith("PROOF CANDIDATE") == inside,
                "proof_candidate_scope_" + uid)
        require(not inside or row["scope"].startswith(PROOF_CANDIDATE_SCOPE),
                "proof_candidate_class_" + uid)
        require(inside or not any(
            d in PROOF_CANDIDATES
            for d in row.get("dependencies", "NONE").split(",")),
                "node_depends_on_proof_candidate_" + uid)
    require(rows["YM4-BOX-R85"]["dependencies"] == "YM4-BOX-R82",
            "second_proof_candidate_builds_on_first")
    require(rows["YM4-BOX-R88"]["dependencies"] == "YM4-BOX-R82,YM4-BOX-R85",
            "third_proof_candidate_builds_on_both")
    require("by a separate AI agent of the same kind as the author, which found "
            "one false sentence in the proof of Lemma A, never used by the programs, repaired since; no owner read recorded"
            "; no external review recorded" in rows["YM4-BOX-R88"]["scope"],
            "third_proof_candidate_review_level")
    require(rows["YM4-BOX-R90"]["dependencies"]
            == "YM4-BOX-R82,YM4-BOX-R85,YM4-BOX-R88",
            "fourth_proof_candidate_builds_on_the_others")
    require("by a separate AI agent of the same kind as the author, which found "
            "no error, reasons added since; no owner read recorded"
            "; no external review recorded" in rows["YM4-BOX-R90"]["scope"],
            "fourth_proof_candidate_review_level")
    require(rows["YM4-BOX-R91"]["dependencies"]
            == "YM4-BOX-R82,YM4-BOX-R85,YM4-BOX-R88,YM4-BOX-R90",
            "fifth_proof_candidate_builds_on_the_others")
    require("by a separate AI agent of the same kind as the author, which found "
            "one missing step and wrong figures in the text, repaired since; no owner read recorded"
            "; no external review recorded" in rows["YM4-BOX-R91"]["scope"],
            "fifth_proof_candidate_review_level")
    require(rows["YM4-BOX-R93"]["dependencies"]
            == "YM4-BOX-R82,YM4-BOX-R85,YM4-BOX-R88,YM4-BOX-R90,YM4-BOX-R91",
            "sixth_proof_candidate_builds_on_the_others")
    require("by a separate AI agent of the same kind as the author, which found "
            "no error, reasons added since; the repository owner reports that he reviewed it"
            "; no external review recorded" in rows["YM4-BOX-R93"]["scope"],
            "sixth_proof_candidate_review_level")
    seventh = rows["YM4-BOX-R132"]
    require(seventh["status"] == "DRAFT_CHECKED"
            and seventh["dependencies"] == "YM4-BOX-R82,YM4-BOX-R85,YM4-BOX-R93",
            "seventh_proof_candidate_builds_on_the_others")
    require("by a separate AI agent of the same kind as the author, which found two errors"
            in seventh["scope"]
            and "checked by the repository owner after the repair, as he states" in seventh["scope"]
            and "no external review recorded" in seventh["scope"]
            and "on the ground of his own check the owner moved the checked homogeneous range"
                in seventh["scope"],
            "seventh_proof_candidate_review_level")
    require("REVIEW132_BOX|date=2026-12-29|class=PROOF_CANDIDATE|" in text
            and "range=0<beta<=93/100" in text
            and "|corrected=2026-12-29:PRODUCT_ROUNDING,CUT_AFTER_INSERTION,CUT_OF_ALL_24_FACES|" in text
            and "|errors_found_by=SECOND_READER|" in text
            and "|owner_read=RECORDED_2026-12-29_REPAIRED_VERSION|external_review=NONE|" in text
            and "|largest_range_known_to_this_project=YES|record_claimed=NO|" in text,
            "review_132_summary_missing")
    eighth = rows["YM4-BOX-R136"]
    require(eighth["status"] == "DRAFT_CHECKED"
            and eighth["dependencies"] == "YM4-BOX-R82,YM4-BOX-R93,YM4-BOX-R132",
            "eighth_proof_candidate_builds_on_the_others")
    require("no owner read recorded; no external review recorded; this node does not move "
            "the checked homogeneous range, which stays 0 < beta <= 93/100" in eighth["scope"],
            "eighth_proof_candidate_review_level")
    require("REVIEW136_BOX|date=2026-12-30|class=PROOF_CANDIDATE|" in text
            and "|range=93/100<=beta<=95/100|" in text
            and "|owner_read=NONE_RECORDED|external_review=NONE"
                "|checked_range_unchanged=0<beta<=93/100|record_claimed=NO|" in text,
            "review_136_summary_missing")
    require("CHECKED_RANGE|date=2026-12-29|moved_by=OWNER"
            "|ground=OWNER_CHECK_OF_YM4-BOX-R82_AND_YM4-BOX-R132|from=17/50|to=93/100"
            "|volumes=EVEN_CUBIC_SLICES_SIDE_GE_4|spacing=FIXED|outside_review=NONE|" in text,
            "checked_range_summary_missing")
    require("REPORTED_READING_R132|date=2026-12-29|reported_by=OWNER|reader=SECOND_PERSON"
            "|name=TO_BE_CONFIRMED_BY_HER|written_comments=NONE|covers=REVIEW132_REPAIRED_VERSION"
            "|outcome=GOOD|counts_as_external_review=NO|" in text,
            "reported_reading_of_review_132")
    for uid in COULOMB_FLOOR:
        require(rows[uid]["status"] == "DRAFT_CHECKED"
                and "NO HUMAN REVIEW" in rows[uid]["scope"]
                and "YM4-27S asks for angles up to 1/30 and stays OPEN" in rows[uid]["scope"],
                "coulomb_floor_scope_" + uid)
    require("REVIEWS128_130_FLOOR|date=2026-12-29|" in text
            and "|floor_2/5_to_angle=1/90|" in text
            and "|target_angle=1/30|YM4_27S=OPEN|review131=SEE_REVIEW131_FLOOR|" in text,
            "reviews_128_130_summary_missing")
    require("REVIEW131_FLOOR|date=2026-12-29|" in text
            and "|floor_1/10_to_angle=1/40|" in text
            and "|error_found_by=SECOND_READER|second_reader=AI_AGENT_OF_THE_SAME_KIND|target_angle=1/30|YM4_27S=OPEN|human_review=NONE|" in text
            and "found one false estimate, repaired since" in rows["YM4-FORTIETH-R131"]["scope"],
            "review_131_summary_missing")
    require("REVIEWS133_135_FLOOR|date=2026-12-30|" in text
            and "|floor_1/10_to_angle=1/36|floor_1/100_to_angle=1/33|" in text
            and "|false_estimates_found=NONE|working_milestone_of_the_owner=1/36_FLOOR_1/10|target_angle=1/30|YM4_27S=OPEN|human_review=NONE|" in text
            and all("which found no false estimate" in rows[uid]["scope"] for uid in COULOMB_FLOOR[4:]),
            "reviews_133_135_summary_missing")
    # Review 137 leaves the background.  Its scope has to say what the reader found, that large fields are not treated and that YM4-27S stays OPEN.
    away = rows["YM4-SMALL-FIELDS-R137"]
    require(away["status"] == "DRAFT_CHECKED"
            and away["dependencies"] == "YM4-COULOMB-R128,YM4-FORTIETH-R131,YM4-THIRTY-SIXTH-R134,YM4-THIRTY-THIRD-R135",
            "review_137_dependencies")
    require("NO HUMAN REVIEW" in away["scope"]
            and "which found one error, a missing factor in the density" in away["scope"]
            and "the repaired text was not read again" in away["scope"]
            and "Fields further out are not treated; no second step" in away["scope"]
            and "YM4-27S asks for angles up to 1/30 and stays OPEN" in away["scope"],
            "review_137_scope")
    require("REVIEW137_SMALL_FIELDS|date=2026-12-30|" in text
            and "|radius_on_every_link=1/1100|background_angle_le=1/43|floors=1/100,1/1000|" in text
            and "|errors_found=ONE_MISSING_FACTOR_IN_THE_DENSITY_REPAIRED|repaired_text_read_again=NO|large_fields=NOT_TREATED|target_coupling_9^7=NOT_REACHED|YM4_27S=OPEN|human_review=NONE|" in text,
            "review_137_summary_missing")
    # Review 139 enlarges the radius of Review 137.  What was read, who found the estimate, and what is not reached have to be said.
    wider = rows["YM4-LARGER-RADIUS-R139"]
    require(wider["status"] == "DRAFT_CHECKED"
            and wider["dependencies"] == "YM4-SMALL-FIELDS-R137,YM4-THIRTY-SIXTH-R134,YM4-THIRTY-THIRD-R135,YM4-FORTIETH-R131",
            "review_139_dependencies")
    require("NO HUMAN REVIEW" in wider["scope"]
            and "the sharper lift was found by another AI system of the owner" in wider["scope"]
            and "the packaged programs and the final text were not read again" in wider["scope"]
            and "Fields further out are not treated; no second step" in wider["scope"]
            and "YM4-27S asks for angles up to 1/30 and stays OPEN" in wider["scope"],
            "review_139_scope")
    require("REVIEW139_LARGER_RADIUS|date=2026-12-31|" in text
            and "|radius_1/315_background_angle_le=1/150|radius_1/307_background_angle_le=1/480|floors=1/20,1/40_AND_1/10,1/20|" in text
            and "|earlier_results_that_fall=NONE|large_fields=NOT_TREATED|target_coupling_9^7=NOT_REACHED|YM4_27S=OPEN|human_review=NONE|" in text,
            "review_139_summary_missing")
    # Review 147: decay at every distance and a weak coupling of far coarse links, still one step, enormous beta, flat coarse fields.
    every = rows["YM4-ALL-DISTANCES-R147"]
    require(every["status"] == "DRAFT_CHECKED" and every["dependencies"] == "YM4-FULL-DECAY-R146,YM4-FULL-MEASURE-R144", "review_147_dependencies")
    require("NO HUMAN REVIEW" in every["scope"] and "beta >= 9^23" in every["scope"] and "with an angle <= 4e-11, everywhere" in every["scope"] and "Coarse fields with a larger square are not treated" in every["scope"]
            and "not the mass gap" in every["scope"] and "gives no form of this action that a next step could use; no second step" in every["scope"]
            and "the first proof of Corollary L was wrong" in every["scope"] and "YM4-27S asks for angles up to 1/30 and stays OPEN" in every["scope"],
            "review_147_scope")
    require("REVIEW147_ALL_DISTANCES|date=2027-01-02|" in text
            and "|beta_ge=9^23|coarse_angle_le=4e-11|" in text
            and "|form_of_the_blocked_action_for_a_next_step=NOT_SHOWN|steps=ONE|mass_gap=NOT_SHOWN|" in text,
            "review_147_summary_missing")
    # Review 146: decay of the full measure of one step, down to a small level only, for enormous beta.
    level = rows["YM4-FULL-DECAY-R146"]
    require(level["status"] == "DRAFT_CHECKED" and level["dependencies"] == "YM4-FULL-MEASURE-R144,YM4-NEARLY-FLAT-R143,YM4-DECAY-R142", "review_146_dependencies")
    require("NO HUMAN REVIEW" in level["scope"] and "beta >= 9^22" in level["scope"] and "does not go to zero" in level["scope"] and "Coarse fields with a larger square are not treated" in level["scope"]
            and "not the mass gap; no locality of the blocked action" in level["scope"] and "YM4-27S asks for angles up to 1/30 and stays OPEN" in level["scope"],
            "review_146_scope")
    require("REVIEW146_FULL_DECAY|date=2027-01-02|" in text
            and "|beta_ge=9^22|coarse_angle_le=1e-10|" in text
            and "|decay_to_zero=NOT_SHOWN|locality_of_the_blocked_action=NOT_SHOWN|steps=ONE|" in text,
            "review_146_summary_missing")
    # Review 145 proves that the background exists that Reviews 131 to 143 assume, over nearly flat coarse fields only.
    exists = rows["YM4-BACKGROUND-R145"]
    require(exists["status"] == "DRAFT_CHECKED" and exists["dependencies"] == "YM4-FULL-MEASURE-R144,YM4-NEARLY-FLAT-R143,YM4-AVERAGE-FIELD-R141,YM4-LINKS-AND-SQUARES-R140,YM4-SMALL-FIELDS-R137", "review_145_dependencies")
    require("NO HUMAN REVIEW" in exists["scope"] and "every square of the coarse field with an angle <= 1/2500" in exists["scope"] and "Coarse fields with a larger square are not treated" in exists["scope"]
            and "its bound is not uniform in the volume" in exists["scope"] and "mirror images left out, in the text and in both chains" in exists["scope"]
            and "YM4-27S asks for angles up to 1/30 and stays OPEN" in exists["scope"],
            "review_145_scope")
    require("REVIEW145_BACKGROUND|date=2027-01-01|" in text
            and "|coarse_angle_le=1/2500|background=EXISTS|fine_angle_le=1/680|factor_le=3.66|" in text
            and "|decay_of_the_full_measure=NOT_SHOWN|steps=ONE|" in text,
            "review_145_summary_missing")
    # Review 144 treats the full measure of one step, for enormous beta, over nearly flat coarse fields, with smeared averages.  It shows no decay.
    whole = rows["YM4-FULL-MEASURE-R144"]
    require(whole["status"] == "DRAFT_CHECKED" and whole["dependencies"] == "YM4-NEARLY-FLAT-R143,YM4-AVERAGE-FIELD-R141,YM4-SMALL-FIELDS-R137", "review_144_dependencies")
    require("NO HUMAN REVIEW" in whole["scope"] and "beta >= 9^19" in whole["scope"] and "every square of the coarse field with an angle <= 3e-9" in whole["scope"]
            and "no connection with the cut-off measures of YM4-LINKS-AND-SQUARES-R140 to YM4-DECAY-R142" in whole["scope"] and "no decay of correlations; not the mass gap" in whole["scope"]
            and "YM4-27S asks for angles up to 1/30 and stays OPEN" in whole["scope"],
            "review_144_scope")
    require("REVIEW144_FULL_MEASURE|date=2027-01-01|" in text
            and "|beta_ge=9^19|coarse_angle_le=3e-9|averages=UP_TO_ETA|" in text
            and "|decay=NOT_SHOWN|connection_with_the_cut_off_measures=NONE|steps=ONE|" in text,
            "review_144_summary_missing")
    # Review 143 says which nearly flat fields lie in the set of Review 140.  It bounds no weight, and only fields with the averages of a much flatter background are treated.
    flat = rows["YM4-NEARLY-FLAT-R143"]
    require(flat["status"] == "DRAFT_CHECKED"
            and flat["dependencies"] == "YM4-DECAY-R142,YM4-ALL-LINKS-R142,YM4-AVERAGE-FIELD-R141,YM4-LINKS-AND-SQUARES-R140,YM4-LARGER-RADIUS-R139,YM4-SMALL-FIELDS-R137,YM4-FORTIETH-R131",
            "review_143_dependencies")
    require("NO HUMAN REVIEW" in flat["scope"] and "angles <= 1/20000 whose existence is assumed" in flat["scope"] and "with exactly its block averages" in flat["scope"]
            and "The weight of the fields outside the set of YM4-LINKS-AND-SQUARES-R140 is not bounded" in flat["scope"]
            and "fields whose averages belong to no such background are not treated" in flat["scope"] and "YM4-27S asks for angles up to 1/30 and stays OPEN" in flat["scope"],
            "review_143_scope")
    require("REVIEW143_NEARLY_FLAT_FIELDS|date=2027-01-01|" in text
            and "|background_angle_le=1/20000|field_angle_le_1/1300=IN_THE_SET_OF_REVIEW_140|" in text
            and "|existence_of_the_background=ASSUMED|weight_of_the_fields_outside=NOT_BOUNDED|" in text,
            "review_143_summary_missing")
    # Review 142 treats all links at once on that set, and the decay of correlations on other sets.  Everything that this does not say has to be said.
    every, decay = rows["YM4-ALL-LINKS-R142"], rows["YM4-DECAY-R142"]
    below = "YM4-AVERAGE-FIELD-R141,YM4-LINKS-AND-SQUARES-R140,YM4-LARGER-RADIUS-R139,YM4-SMALL-FIELDS-R137,YM4-THIRTY-THIRD-R135,YM4-FORTIETH-R131"
    require(every["status"] == decay["status"] == "DRAFT_CHECKED"
            and every["dependencies"] == below and decay["dependencies"] == "YM4-ALL-LINKS-R142," + below,
            "review_142_dependencies")
    require(all("NO HUMAN REVIEW" in t["scope"] and "whose existence is assumed" in t["scope"] and "the fields outside are not treated" in t["scope"]
                and "YM4-27S asks for angles up to 1/30 and stays OPEN" in t["scope"] for t in (every, decay))
            and "with angles <= 1/3000" in every["scope"] and "with angles <= 1/360" in decay["scope"]
            and "decay is not shown on the set of YM4-LINKS-AND-SQUARES-R140 itself" in decay["scope"]
            and "between 9^7 and 9^10 nothing is said about the mass of such sets" in decay["scope"] and "not the mass gap" in decay["scope"],
            "review_142_scope")
    require("REVIEW142_ALL_LINKS_AND_DECAY|date=2027-01-01|" in text
            and "|all_at_once=beta_ge_9^7_AND_angle_le_1/3000|one_link_beyond_4/5_le=11e-7|one_square_beyond_4/5_le=4e-7|" in text
            and "|decay_length_in_blocks=100|decay_on_the_set_of_Review_140=NOT_SHOWN|such_a_set_holds_almost_everything=beta_ge_9^10|measures=CUT_OFF|" in text,
            "review_142_summary_missing")
    # Review 141 bounds the averages on the set of Review 140, for smaller backgrounds.  Everything that this does not say has to be said.
    mean = rows["YM4-AVERAGE-FIELD-R141"]
    require(mean["status"] == "DRAFT_CHECKED"
            and mean["dependencies"] == "YM4-LINKS-AND-SQUARES-R140,YM4-LARGER-RADIUS-R139,YM4-SMALL-FIELDS-R137,YM4-THIRTY-THIRD-R135,YM4-FORTIETH-R131",
            "review_141_dependencies")
    require("NO HUMAN REVIEW" in mean["scope"]
            and "with angles <= 1/3000 whose existence is assumed" in mean["scope"]
            and "the fields outside and all links at once are not treated; no second step" in mean["scope"]
            and "YM4-27S asks for angles up to 1/30 and stays OPEN" in mean["scope"],
            "review_141_scope")
    require("REVIEW141_AVERAGE_FIELD|date=2027-01-01|" in text
            and "|beta_at_least=9^7|background_angle_le=1/3000|average_of_a_link_le=1/15_OF_1/173|average_of_a_square_le=1/20_OF_1/205|" in text
            and "|measure=CUT_OFF_AT_THE_SET|one_link_or_square_at_a_time=YES|existence_of_the_background=ASSUMED|" in text
            and "|false_estimates_found=NONE|large_fields=NOT_TREATED|YM4_27S=OPEN|human_review=NONE|" in text,
            "review_141_summary_missing")
    # Review 140 meets the yardstick at 9^7 for a measure that is cut off.  Everything that this does not say has to be said.
    held = rows["YM4-LINKS-AND-SQUARES-R140"]
    require(held["status"] == "DRAFT_CHECKED"
            and held["dependencies"] == "YM4-LARGER-RADIUS-R139,YM4-SMALL-FIELDS-R137,YM4-THIRTY-THIRD-R135,YM4-FORTIETH-R131",
            "review_140_dependencies")
    require("NO HUMAN REVIEW" in held["scope"]
            and "whose existence is assumed" in held["scope"]
            and "The measure is cut off at the set: its mean, the fields outside and all links at once are not treated; no second step" in held["scope"]
            and "YM4-27S asks for angles up to 1/30 and stays OPEN" in held["scope"],
            "review_140_scope")
    require("REVIEW140_LINKS_AND_SQUARES|date=2026-12-31|" in text
            and "|beta_at_least=9^7|background_angle_le=1/360|links_le=1/173|squares_le=1/205|" in text
            and "|measure=CUT_OFF_AT_THE_SET|mean=NOT_BOUNDED|existence_of_the_background=ASSUMED|" in text
            and "|false_estimates_found=NONE|large_fields=NOT_TREATED|YM4_27S=OPEN|human_review=NONE|" in text,
            "review_140_summary_missing")
    bridge = rows[CONDITIONAL_BRIDGE]
    require(bridge["status"] == "CONDITIONAL"
            and bridge["scope"].startswith("CONDITIONAL: if ")
            and "the hypothesis is OPEN; not a proof of the mass gap"
                in bridge["scope"]
            and bridge["dependencies"] == "YM4-04",
            "conditional_bridge_scope")
    require(not any(CONDITIONAL_BRIDGE in row.get("dependencies", "").split(",")
                    for row in rows.values()),
            "node_depends_on_conditional_bridge")
    landing = rows[CONDITIONAL_LANDING]
    require(landing["status"] == "CONDITIONAL"
            and landing["scope"].startswith("CONDITIONAL: ")
            and "proves no case of the hypothesis H(l)" in landing["scope"]
            and "no mass gap" in landing["scope"],
            "conditional_landing_scope")
    require(not any(CONDITIONAL_LANDING in row.get("dependencies", "").split(",")
                    for row in rows.values()),
            "node_depends_on_conditional_landing")
    # Review 95: certificates for the polynomial cores only. They must say so, and they must
    # not be a dependency of any proof candidate, which would make the chain look checked.
    certificates = rows["YM4-CERT-R95"]
    require(certificates["status"] == "DRAFT_CHECKED"
            and certificates["scope"].startswith("CERTIFICATES: ")
            and "they cover those cores only" in certificates["scope"]
            and certificates["dependencies"] == "YM4-04",
            "certificates_scope")
    require(not any("YM4-CERT-R95" in row.get("dependencies", "").split(",")
                    for row in rows.values()),
            "node_depends_on_certificates")
    # Review 96: matrix laws. Three of its six are checked on instances only, and the scope
    # has to say so, so that an instance check is never read as a proof.
    laws = rows["YM4-MATRIX-R96"]
    require(laws["status"] == "DRAFT_CHECKED"
            and laws["scope"].startswith("MATRIX LAWS: ")
            and "CHECKED ON INSTANCES ONLY and are not proved here" in laws["scope"]
            and "instances are not a proof of a general law" in laws["scope"]
            and laws["dependencies"] == "YM4-04",
            "matrix_laws_scope")
    # Review 97: the exact cost of the landing step. Theorem E is proved, but the blocking
    # measurement in its note is floating point, and one spacing is not all spacings; the
    # scope has to say both, so that the node is never read as closing the landing.
    cost = rows["YM4-LANDING-COST-R97"]
    require(cost["status"] == "DRAFT_CHECKED"
            and cost["scope"].startswith("LANDING COST: ")
            and "THE BLOCKING MEASUREMENT IN THE NOTE IS FLOATING POINT AND OUTSIDE THE CERTIFICATE PATH" in cost["scope"]
            and "ONE SPACING IS NOT ALL SPACINGS" in cost["scope"]
            and "ITS LANDING READING IS WITHDRAWN BY YM4-CORRECTION-R99" in cost["scope"]
            and "YM4-LANDING-R94 stays CONDITIONAL" in cost["scope"]
            and cost["dependencies"] == "YM4-04",
            "landing_cost_scope")
    # Review 98: the three laws of Review 96 closed. The scope has to keep saying what is still
    # out of reach, so that a closed law is never read as a closed theorem.
    laws = rows["YM4-LAWS-R98"]
    require(laws["status"] == "DRAFT_CHECKED"
            and laws["scope"].startswith("LAWS CLOSED: ")
            and "AN ODD FIRST EXPONENT IS NOT COVERED" in laws["scope"]
            and "THE SCOPE OF YM4-MATRIX-R96 IS NOT REWRITTEN" in laws["scope"]
            and laws["dependencies"] == "YM4-MATRIX-R96",
            "laws_closed_scope")
    # Review 99: the correction. Its scope has to keep saying that the measurement did not test the
    # inequality, which is not the same as saying the inequality fails.
    fix = rows["YM4-CORRECTION-R99"]
    require(fix["status"] == "DRAFT_CHECKED"
            and fix["scope"].startswith("CORRECTION: ")
            and "THE LANDING READING OF SECTIONS 5 AND 6 OF YM4-LANDING-COST-R97 IS WITHDRAWN" in fix["scope"]
            and "Theorem E of that node is proved and UNAFFECTED" in fix["scope"]
            and "NOT that the inequality fails" in fix["scope"]
            and "SUPERSEDED BY YM4-MODEL-R100" in fix["scope"]
            and fix["dependencies"] == "YM4-LANDING-COST-R97",
            "correction_scope")
    require("REVIEW99_CORRECTION|date=2026-12-24|class=CORRECTION" in text
            and "withdrawn=THE_LANDING_READING" in text
            and "unaffected=THEOREM_E,LOSS_TABLES_OF_R94_AND_R97" in text,
            "review_99_summary_missing")
    # Review 100: the correction of the correction. Its scope has to keep both halves: the procedure
    # identifies one number exactly, and the landing reading stays withdrawn all the same.
    exact = rows["YM4-MODEL-R100"]
    require(exact["status"] == "DRAFT_CHECKED"
            and exact["scope"].startswith("CORRECTION: ")
            and "COROLLARY F2 OF YM4-CORRECTION-R99 IS WITHDRAWN" in exact["scope"]
            and "THE LANDING READING OF YM4-LANDING-COST-R97 STAYS" in exact["scope"]
            and "NOTHING BOUNDS THE BOX-NUMBER ERROR OF THE MODEL" in exact["scope"]
            and exact["dependencies"] == "YM4-LANDING-COST-R97,YM4-CORRECTION-R99",
            "model_correction_scope")
    require("REVIEW100_MODEL|date=2026-12-24|class=CORRECTION" in text
            and "the_procedure_identifies_one_number_exactly=THE_BOX_NUMBER_OF_THE_FITTED_MODEL" in text
            and "what_is_needed=A_BOUND_ON_THE_BOX_NUMBER_ERROR_OF_A_TRUNCATED_LOCAL_FIT" in text
            and "landing_reading_of_YM4-LANDING-COST-R97=STAYS_WITHDRAWN" in text,
            "review_100_summary_missing")
    # Review 101: the error bound. Its scope has to keep both hypotheses and the open quantity, so that
    # a bound conditional on them is never read as a bound.
    bound = rows["YM4-BOUND-R101"]
    require(bound["status"] == "DRAFT_CHECKED"
            and bound["scope"].startswith("ERROR BOUND: ")
            and "THE BOUND DOES NOT GROW WITH THE VOLUME OF A TIME SLICE" in bound["scope"]
            and "NEEDS A TIME-LOCAL TRANSFER REPRESENTATION AND POSITIVITY" in bound["scope"]
            and "WHAT REMAINS OPEN IS A BOUND ON THE OPERATOR NORM" in bound["scope"]
            and bound["dependencies"] == "YM4-04",
            "error_bound_scope")
    require("REVIEW101_BOUND|date=2026-12-24|class=ERROR_BOUND" in text
            and "eigenvalues=NONE" in text
            and "still_open=A_BOUND_ON_THE_OPERATOR_NORM_OF_THE_UNEXPLAINED_PART_OF_THE_BLOCKED_ACTION" in text,
            "review_101_summary_missing")
    # Review 102: the multiplicative bound. Its scope has to say that it does NOT supersede the bound of
    # YM4-BOUND-R101, so that two proved bounds are never read as one replacing the other.
    tight = rows["YM4-TIGHT-R102"]
    require(tight["status"] == "DRAFT_CHECKED"
            and tight["scope"].startswith("MULTIPLICATIVE BOUND: ")
            and "IT DOES NOT SUPERSEDE THEOREM H OF YM4-BOUND-R101" in tight["scope"]
            and "WHAT REMAINS OPEN IS A BOUND ON THE OPERATOR NORM" in tight["scope"]
            and tight["dependencies"] == "YM4-BOUND-R101",
            "multiplicative_bound_scope")
    require("REVIEW102_TIGHT|date=2026-12-24|class=MULTIPLICATIVE_BOUND" in text
            and "does_not_supersede=YM4-BOUND-R101_THEOREM_H" in text
            and "small_box_number_J_tighter=313_of_377" in text,
            "review_102_summary_missing")
    # Review 103: one hypothesis discharged. The scope has to keep saying which one still stands, and
    # that the sharpening is a small gain, so that neither is read as more than it is.
    stl = rows["YM4-STALE-R117"]
    require(stl["status"] == "DRAFT_CHECKED"
            and stl["scope"].startswith("HOUSEKEEPING CORRECTION, FOUND BY AN ADVERSARIAL AGENT "
                                        "REVIEW AND NOT BY THE AUTHOR, AND THE LAST OF THAT AUDIT "
                                        "OPEN ITEMS; ")
            and "NO THEOREM IS WITHDRAWN AND NO CONCLUSION CHANGES" in stl["scope"]
            and "EVERY DEFECT HERE IS IN WHAT A RECEIPT OR A NOTE SAYS ABOUT A RESULT AND NOT IN "
                "THE RESULT" in stl["scope"]
            and "IT APPLIED THAT CORRECTION FORWARD ONLY" in stl["scope"]
            and "CERTIFIED RATHER THAN ASSUMED" in stl["scope"]
            and "THIS DOES NOT ADVANCE THE OPEN QUESTION" in stl["scope"]
            and stl["dependencies"] == "YM4-CLOSE-R110,YM4-FOUR-R109,YM4-BLOCK-R108"
                                       ",YM4-CLUSTER-R105",
            "stale_scope")
    require("REVIEW117_STALE|date=2026-12-26|class=HOUSEKEEPING_CORRECTION" in text
            and "departures_checked=11|all_meet_the_corrected_requirement=YES"
                "|smallest_headroom=22" in text
            and "summed_to=4|honest_limit=192|alpha_unchanged=YES" in text
            and "explicit_majorant_supplied_and_dominates=YES" in text
            and "theorems_withdrawn=NONE|conclusions_changed=NONE" in text
            and "mutations_run=10|mutations_caught=10" in text,
            "review_117_summary_missing")
    cr = rows["YM4-CORE-R125"]
    require(cr["status"] == "DRAFT_CHECKED"
            and cr["scope"].startswith("INDEPENDENT RE-DERIVATION PLUS A MARGIN MAP")
            and "DOES NOT DISCHARGE THE EXPOSURE" in cr["scope"]
            and "A THIRD AI READING" in cr["scope"]
            and "DOES NOT DEPEND ON THEM" in cr["scope"]
            and "ALL FOUR AGREE WITH WHAT IS PUBLISHED" in cr["scope"]
            and "IS NOT CERTIFIED BY THIS PROGRAM" in cr["scope"]
            and "A PROPERTY OF THE LAST CELL AND NOT OF THE RESULT" in cr["scope"]
            and cr["dependencies"] == "YM4-BOUND-R101,YM4-WINDOW-R124",
            "core_scope")
    require("REVIEW125_CORE|date=2026-12-26" in text
            and "cubic_slice=492|square_slice=84|AGREE=YES" in text
            and "alternating_sum=1536|CANCELS=YES" in text
            and "STANDING_EXPOSURE_DISCHARGED=NO" in text
            and "THREE_AI_READINGS_ARE_NOT_A_HUMAN_READING" in text,
            "review_125_summary_missing")
    wd = rows["YM4-WINDOW-R124"]
    require(wd["status"] == "DRAFT_CHECKED"
            and wd["scope"].startswith("NEGATIVE RESULT ABOUT A ROUTE RANGE AND A WITHDRAWAL")
            and "THAT SUGGESTION WAS BACKWARDS AND IS WITHDRAWN HERE" in wd["scope"]
            and "THE WINDOW NARROWS AS THE SLICE GROWS" in wd["scope"]
            and "NOTHING CERTIFIED IS LOST" in wd["scope"]
            and "ASYMPTOTIC FREEDOM IS A STATED PHYSICAL INPUT" in wd["scope"]
            and "H4 DOES NOT REST ON IT" in wd["scope"]
            and "REVIEWS 105, 106 AND 107 ARE NOT SHOWN TO BE WRONG AND THEIR THEOREMS STAND"
                in wd["scope"]
            and wd["dependencies"] == "YM4-ROUTES-R123,YM4-CLUSTER-R105,YM4-CHARS-R107",
            "window_scope")
    require("REVIEW124_WINDOW|date=2026-12-26" in text
            and "H2=THE_WINDOW_NARROWS_AS_THE_SLICE_GROWS|widest_wilson_x10^4=571" in text
            and "checked_endpoint_17/50=INADMISSIBLE|candidate_top_33/50=INADMISSIBLE" in text
            and "REVIEW_123_BLOCKING_SUGGESTION=WITHDRAWN" in text
            and "H5=ASYMPTOTIC_FREEDOM_IS_A_STATED_INPUT_NOT_CERTIFIED|H4_rests_on_it=NO" in text,
            "review_124_summary_missing")
    require("CORRECTED BY YM4-WINDOW-R124" in rows["YM4-ROUTES-R123"]["scope"],
            "YM4-ROUTES-R123 does not carry its correction")
    rt = rows["YM4-ROUTES-R123"]
    require(rt["status"] == "DRAFT_CHECKED"
            and rt["scope"].startswith("COMPARISON OF THE TWO ROUTES, FOUND BY ASKING FOR THE FIRST "
                                       "TIME WHETHER THE TWO ROUTES")
            and "IS A STATED MODELLING CHOICE AND IS NOT PROVED HERE" in rt["scope"]
            and "THE PER-EXCITATION ROUTE IS EXHAUSTED AT SCALE FIVE" in rt["scope"]
            and "FLOATING-POINT RECONNAISSANCE OUTSIDE BOTH REPOSITORIES" in rt["scope"]
            and "NO CERTIFIED NUMBER DEPENDS ON THEM" in rt["scope"]
            and "THIS REVIEW DOES NOT CLAIM THE ROUTES CANNOT MEET" in rt["scope"]
            and "EXACTLY HYPOTHESIS H, YM4-27, WHICH IS OPEN AND UNTOUCHED" in rt["scope"]
            and rt["dependencies"] == "YM4-VOLUME-R120,YM4-TAIL-R122,YM4-CHARS-R107"
                                      ",YM4-REPAIRS-R114",
            "routes_scope")
    require("REVIEW123_ROUTES|date=2026-12-26" in text
            and "G2=PER_EXCITATION_ROUTE_EXHAUSTED_AT_SCALE=5" in text
            and "G3=REQUIRED_COUPLING_GROWS_AS_S^(3/2)|bracket=34_TO_36" in text
            and "G4=NOTHING_CERTIFIES_THAT_THE_TWO_ROUTES_MEET" in text
            and "claim_that_the_routes_CANNOT_meet=NOT_MADE" in text
            and "vacuous_controls_replaced_before_freezing=2" in text,
            "review_123_summary_missing")
    tl = rows["YM4-TAIL-R122"]
    require(tl["status"] == "DRAFT_CHECKED"
            and tl["scope"].startswith("CORRECTION PLUS A CLOSED OPEN ITEM, FOUND BY THE AUTHOR "
                                       "RE-CHECKING HIS OWN FIGURES AFTER THE MERGE")
            and "IT IS NOT" in tl["scope"]
            and "YM4-BAND-R118 OVER-CORRECTED" in tl["scope"]
            and "GRADED HEAD PLUS ONE TAIL BLOCK" in tl["scope"]
            and "THEOREM S DOES NOT NEED THE GRADING ABOVE LEVEL FIVE" in tl["scope"]
            and "STANDS AS A FACT" in tl["scope"]
            and "WHAT IS WITHDRAWN IS ONLY THE SUGGESTION THAT THEOREM S IS THEREBY IN TROUBLE"
                in tl["scope"]
            and "CERTIFIED FOR PAIRS UP TO 192 AND NOT PROVED FOR ALL PAIRS" in tl["scope"]
            and tl["dependencies"] == "YM4-BAND-R118,YM4-CLUSTER-R105,YM4-STALE-R117"
                                      ",YM4-VOLUME-R120",
            "tail_scope")
    require("REVIEW122_TAIL|date=2026-12-26" in text
            and "F1=REVIEW_118_GAIN_19_WITHDRAWN_FOR_52" in text
            and "chain=340_THEN_77_THEN_52" in text
            and "F2=GRADED_HEAD_0..5_PLUS_ONE_TAIL_BLOCK|pairs_certified=9216" in text
            and "tail_parts_per_10^18_of_budget=3998988|uses_the_decomposition=NO" in text
            and "REVIEW_118_OPEN_ITEM=CLOSED" in text,
            "review_122_summary_missing")
    require("CORRECTED BY YM4-TAIL-R122" in rows["YM4-BAND-R118"]["scope"],
            "YM4-BAND-R118 does not carry its correction")
    ldg = rows["YM4-LEDGER-R121"]
    require(ldg["status"] == "DRAFT_CHECKED"
            and ldg["scope"].startswith("CORRECTION OF THIS AUTHOR OWN ARITHMETIC, FOUND BY THE "
                                        "AUTHOR RE-READING THE FINDINGS AFTER THE MERGE")
            and "PUBLISHED ITS OWN MISCOUNT" in ldg["scope"]
            and "SIX serious items where the findings file carries SEVEN" in ldg["scope"]
            and "NOTHING ELSE IN REVIEWS 118, 119 OR 120 MOVES" in ldg["scope"]
            and "IF ANYTHING STRONGER" in ldg["scope"]
            and "THE FINDINGS FILE IS OUTSIDE BOTH REPOSITORIES" in ldg["scope"]
            and "NOT a statement that Reviews 105 to 107 are correct" in ldg["scope"]
            and ldg["dependencies"] == "YM4-BAND-R118,YM4-STALE-R117",
            "ledger_scope")
    require("REVIEW121_LEDGER|date=2026-12-26" in text
            and "E1=SEVEN_SERIOUS_ITEMS_NOT_SIX|per_closer=1,2,3,1|per_source=2,3,2" in text
            and "published=6,1,5|corrected=7,1,6" in text
            and "uncaught_mutations_that_exposed_real_gaps=2_NOW_PINNED" in text,
            "review_121_summary_missing")
    bnd = rows["YM4-BAND-R118"]
    require(bnd["status"] == "DRAFT_CHECKED"
            and bnd["scope"].startswith("CORRECTION WITH A STRUCTURAL LIMIT, FOUND BY AN "
                                        "ADVERSARIAL AGENT REVIEW AND NOT BY THE AUTHOR")
            and "AND THAT CHECK IS AT LEVEL ONE" in bnd["scope"]
            and "the width of the level-m band is M FACTORIAL" in bnd["scope"]
            and "THE LEVELS STOP AT SIX" in bnd["scope"]
            and "THIS DOES NOT SAY THE SPECTRAL GAP FAILS" in bnd["scope"]
            and "NO REPLACEMENT FOR THAT TAIL IS SUPPLIED HERE" in bnd["scope"]
            and "THE GAIN OF REVIEWS 105 TO 107 IS REAL BUT IT IS THE SQUARE ROOT OF THE VOLUME "
                "AND NOT THE REMOVAL OF THE VOLUME" in bnd["scope"]
            and bnd["dependencies"] == "YM4-CHARS-R107,YM4-LEVELS-R106,YM4-BUDGET-R116"
                                       ",YM4-STALE-R117",
            "band_scope")
    chn = rows["YM4-CHAIN-R119"]
    require(chn["status"] == "DRAFT_CHECKED"
            and chn["scope"].startswith("REPAIR THAT CLOSES A HOLE, FOUND BY AN ADVERSARIAL AGENT "
                                        "REVIEW AND NOT BY THE AUTHOR")
            and "THE HYPOTHESIS WAS ASSUMED, NOT DERIVED" in chn["scope"]
            and "THE HOLE IS CLOSED HERE" in chn["scope"]
            and "THE WITNESS IS EXHIBITED, NOT DERIVED IN CLOSED FORM" in chn["scope"]
            and "NO CONCLUSION OF REVIEW 106 MOVES" in chn["scope"]
            and chn["dependencies"] == "YM4-LEVELS-R106,YM4-CLUSTER-R105",
            "chain_scope")
    vol = rows["YM4-VOLUME-R120"]
    require(vol["status"] == "DRAFT_CHECKED"
            and vol["scope"].startswith("CORRECTION OF A HEADLINE, FOUND BY AN ADVERSARIAL AGENT "
                                        "REVIEW AND NOT BY THE AUTHOR")
            and "IT DOES" in vol["scope"]
            and "HALVING EACH TIME THE VOLUME QUADRUPLES" in vol["scope"]
            and "THE BUDGET IS EMPTY AT 3780 PLAQUETTES" in vol["scope"]
            and "THEOREMS R AND S ARE UNTOUCHED" in vol["scope"]
            and "WHAT IS WITHDRAWN IS A STATEMENT ABOUT THE BUDGET AND NOT THE BUDGET"
                in vol["scope"]
            and vol["dependencies"] == "YM4-CLUSTER-R105,YM4-CHARS-R107,YM4-BAND-R118",
            "volume_scope")
    require("REVIEWS118_119_120|date=2026-12-26" in text
            and "serious_items_in_the_findings_on_105_106_107=7|closed_by_review_117=1"
                "|closed_here=6" in text
            and "bands_overlap_from_level=6|grading_available_up_to_level=5" in text
            and "chainings_certified=120|largest_witness=7|smallest_level_gap=14863" in text
            and "budget_empty_from_N=3780" in text
            and "gain_of_reviews_105_to_107=REAL_BUT_SQRT_N_NOT_REMOVAL_OF_N" in text
            and "replacement_for_the_level_sum_above_level_five=NONE_SUPPLIED_HERE" in text
            and "mutations_run=18|mutations_caught=18" in text,
            "reviews_118_119_120_summary_missing")
    require("CORRECTED BY YM4-BAND-R118" in rows["YM4-CHARS-R107"]["scope"]
            and "CHAINING CLOSED BY YM4-CHAIN-R119" in rows["YM4-LEVELS-R106"]["scope"]
            and "FURTHER CORRECTED BY YM4-BAND-R118" in rows["YM4-BUDGET-R116"]["scope"]
            and "CORRECTED BY YM4-BAND-R118" in rows["YM4-STALE-R117"]["scope"]
            and "CORRECTED BY YM4-VOLUME-R120" in rows["YM4-CLUSTER-R105"]["scope"],
            "a corrected node does not carry its correction")
    bud = rows["YM4-BUDGET-R116"]
    require(bud["status"] == "DRAFT_CHECKED"
            and bud["scope"].startswith("CORRECTION, FOUND BY AN ADVERSARIAL AGENT REVIEW AND NOT "
                                        "BY THE AUTHOR, AND THE OLDEST OF THAT AUDIT FINDINGS TO BE "
                                        "REPAIRED")
            and "LOCKED AT A FIXED RATIO OF SIXTY-FOUR" in bud["scope"]
            and "WAS UNATTAINABLE AT EVERY COUPLING" in bud["scope"]
            and "WHAT IS WITHDRAWN IS THE SIZE OF THE GAIN, NOT ITS EXISTENCE" in bud["scope"]
            and "THEOREM V0, THEOREM V AND LEMMA V2 ARE UNTOUCHED" in bud["scope"]
            and "THIS DOES NOT ADVANCE THE OPEN QUESTION" in bud["scope"]
            and bud["dependencies"] == "YM4-LEVELS-R106",
            "budget_scope")
    require("CORRECTED BY YM4-BUDGET-R116" in rows["YM4-LEVELS-R106"]["scope"]
            and "are WITHDRAWN and become" in rows["YM4-LEVELS-R106"]["scope"]
            and "THEOREM V0, THEOREM V AND LEMMA V2 OF THIS NODE STAND"
                in rows["YM4-LEVELS-R106"]["scope"],
            "the corrected node does not carry its correction")
    require("REVIEW116_BUDGET|date=2026-12-26|class=CORRECTION" in text
            and "locked_at=M_over_m=64" in text
            and "ceiling_at_every_coupling=64|reported_exceeded_it=YES" in text
            and "corrected=49326278/1000000,6222222/1000000,A_FACTOR_OF_ABOUT_77" in text
            and "the_gain_is_still_real_and_large=YES" in text
            and "theorem_V0_theorem_V_lemma_V2=UNTOUCHED" in text
            and "mutations_run=9|mutations_caught=9|non_discriminating_recorded=NONE" in text,
            "review_116_summary_missing")
    bl = rows["YM4-BLIND-R115"]
    require(bl["status"] == "DRAFT_CHECKED"
            and bl["scope"].startswith("AUDIT RESULT, COMPANION TO YM4-CONTROLS-R113, FOUND BY AN "
                                       "ADVERSARIAL AGENT REVIEW AND NOT BY THE AUTHOR; ")
            and "IT WITHDRAWS NO THEOREM" in bl["scope"]
            and "A CERTIFICATE IS BLIND IF ITS VERDICT DOES NOT MOVE WHEN THE THING IT CLAIMS TO "
                "WITNESS MOVES" in bl["scope"]
            and "THE SECOND ROUTE NEVER READS THE GEOMETRIC MEAN" in bl["scope"]
            and "LEMMA J0 ITSELF IS TRUE" in bl["scope"]
            and "THIS DOES NOT ADVANCE THE OPEN QUESTION" in bl["scope"]
            and bl["dependencies"] == "YM4-CONTROLS-R113,YM4-REPAIRS-R114",
            "blind_scope")
    require("REVIEW115_BLIND|date=2026-12-26|class=AUDIT_RESULT" in text
            and "flattened_sign_caught=58_of_60|before_this_it_was_caught=0_of_ANY" in text
            and "pairs=150|first_route_moved=43|second_route_moved=0" in text
            and "instances=150|passed=150|instances_where_the_hypothesis_FAILS=150" in text
            and "mutations_run=8|mutations_caught=8|non_discriminating_recorded=NONE" in text
            and "withdraws=NO_THEOREM|frozen_receipts_rewritten=NONE" in text,
            "review_115_summary_missing")
    rep = rows["YM4-REPAIRS-R114"]
    require(rep["status"] == "DRAFT_CHECKED"
            and rep["scope"].startswith("FOUR REPAIRS, EACH FOUND BY AN ADVERSARIAL AGENT REVIEW "
                                        "AND NOT BY THE AUTHOR OF THE REVIEW IT REPAIRS; ")
            and "NO TRUE THEOREM IS WITHDRAWN" in rep["scope"]
            and "LITERAL TEXT IN A FORMAT STRING" in rep["scope"]
            and "ABOUT FOUR AND A HALF TIMES TIGHTER" in rep["scope"]
            and "TOO WEAK BY THAT FACTOR" in rep["scope"]
            and "DECIMATION IS ANCHORED" in rep["scope"]
            and "THE LEMMA IS TRUE" in rep["scope"]
            and "THE TWO SETS ARE DISJOINT" in rep["scope"]
            and "THIS DOES NOT ADVANCE THE OPEN QUESTION" in rep["scope"]
            and rep["dependencies"] == "YM4-CLOSE-R110,YM4-SHARP-R103,YM4-LAWS-R98",
            "repairs_scope")
    require("YM4-BRIDGE-R89" not in rep["dependencies"]
            and "YM4-LANDING-R94" not in rep["dependencies"],
            "the repairs node depends on a conditional node")
    require("REVIEW114_REPAIRS|date=2026-12-25|class=FOUR_REPAIRS" in text
            and "Z3_evidence_was=ONE_COMPARISON_OF_TWO_CONSTANTS" in text
            and "largest_admissible_reference_box_number=7957/1000000" in text
            and "the_chain_demands_about=4_TIMES_TIGHTER" in text
            and "anchored=16/16_POSITIVE|crossing_the_plane=12/16_BROKEN" in text
            and "the_lemma_is_TRUE=YES" in text
            and "disjoint=YES|overstated=M3_AND_M4_IN_GENERAL,LAWS_CLOSED" in text
            and "no_true_theorem_is_withdrawn=YES|frozen_receipts_rewritten=NONE" in text,
            "review_114_summary_missing")
    ctl = rows["YM4-CONTROLS-R113"]
    require(ctl["status"] == "DRAFT_CHECKED"
            and ctl["scope"].startswith("AUDIT RESULT, FOUND BY AN ADVERSARIAL AGENT REVIEW AND NOT "
                                        "BY THE AUTHOR: ")
            and "A CONTROL IS VACUOUS IF ITS FIRING CONDITION IS ALREADY SATISFIED BY UNTAMPERED "
                "INPUT" in ctl["scope"]
            and "ACCEPTANCE WRITTEN DOWN AS A REJECTION" in ctl["scope"]
            and "NO THEOREM IS WITHDRAWN" in ctl["scope"]
            and "THE FROZEN RECEIPTS OF THOSE REVIEWS ARE NOT REWRITTEN" in ctl["scope"]
            and "THIS DOES NOT ADVANCE THE OPEN QUESTION" in ctl["scope"]
            and ctl["dependencies"] == "YM4-MATRIX-R96",
            "controls_scope")
    require("YM4-LANDING-R94" not in ctl["dependencies"],
            "the audit node depends on the conditional node")
    require("REVIEW113_CONTROLS|date=2026-12-25|class=AUDIT_RESULT" in text
            and "criterion=A_CONTROL_IS_VACUOUS_IF_IT_FIRES_ON_UNTAMPERED_INPUT" in text
            and "vacuous=SEVEN_ACROSS_FOUR_REVIEWS|cases=240|firings_on_clean_input=1680" in text
            and "replacements=FIVE|clean_passes=1200|tampered_firings=1200" in text
            and "withdraws=NO_THEOREM|frozen_receipts_rewritten=NONE" in text
            and "review_96_matters_most=IT_HAS_A_DEPENDANT_YM4-LAWS-R98" in text
            and "depends_on=YM4-MATRIX-R96"
                "|does_not_depend_on=YM4-LANDING-R94_WHICH_IS_CONDITIONAL" in text,
            "review_113_summary_missing")
    fix = rows["YM4-CORRECT-R112"]
    require(fix["status"] == "DRAFT_CHECKED"
            and fix["scope"].startswith("CORRECTION, FOUND BY AN ADVERSARIAL AGENT REVIEW AND NOT BY "
                                        "THE AUTHOR: ")
            and "EVALUATED THE THEORY AT 46/10" in fix["scope"]
            and "BELOW ONE" in fix["scope"]
            and "factor of SIXTY-TWO" in fix["scope"]
            and "LEMMA B1 IS WEAKENED AND NOT CLOSED" in fix["scope"]
            and "THE RADIUS IS NOT RECOMPUTED HERE" in fix["scope"]
            and "WITHOUT DERIVING IT" in fix["scope"]
            and "THIS DOES NOT ADVANCE THE OPEN QUESTION" in fix["scope"]
            and fix["dependencies"] == "YM4-SHARP-R111",
            "correction_scope")
    require("REVIEW112_CORRECT|date=2026-12-25|class=CORRECTION" in text
            and "found_by=AN_ADVERSARIAL_AGENT_REVIEW_NOT_BY_THE_AUTHOR" in text
            and "it_evaluated=46/10|intended=23/10" in text
            and "corrected_suppression=958558/1000000|above_one=NO" in text
            and "window_reported_was=124|window_is=62" in text
            and "lemma_b1=WEAKENED_NOT_CLOSED|A_minus_one_refutation=STANDS" in text
            and "polymer_remainder=NOT_DERIVED_RECORDED_AS_OPEN" in text,
            "review_112_summary_missing")
    sharp3 = rows["YM4-SHARP-R111"]
    require(sharp3["status"] == "DRAFT_CHECKED"
            and sharp3["scope"].startswith("CONVENTION REPAIR AND TWO NEGATIVE RESULTS: ")
            and "TWO ROUTES TO A WIDER RADIUS ARE TRIED AND BOTH FAIL" in sharp3["scope"]
            and "CANNOT BE TAKEN" in sharp3["scope"]
            and "THE RADIUS IS UNCHANGED" in sharp3["scope"]
            and "THIS DOES NOT ADVANCE THE OPEN QUESTION" in sharp3["scope"]
            and "CORRECTED BY YM4-CORRECT-R112" in sharp3["scope"]
            and "BELOW ONE rather than above it" in sharp3["scope"]
            and sharp3["dependencies"] == "YM4-FOUR-R109",
            "sharp_three_scope")
    require("REVIEW111_SHARP|date=2026-12-25"
            "|class=CONVENTION_REPAIR_AND_TWO_NEGATIVE_RESULTS" in text
            and "shared_link_route=FALSE|least_shared_links=0,1,1,1,1|wanted=0,1,2,3,4" in text
            and "measured_growth=ABOUT_25|provable_growth_bound=54"
                "|the_slack_cannot_be_taken=YES" in text
            and "|radius=UNCHANGED" in text
            and "advances_the_open_question=NO|square_roots=NONE" in text,
            "review_111_summary_missing")
    close = rows["YM4-CLOSE-R110"]
    require(close["status"] == "DRAFT_CHECKED"
            and close["scope"].startswith("CORRECTION AND COMPOSITION: ")
            and "THE THRESHOLD USED BY YM4-CLUSTER-R105 TO YM4-FOUR-R109 WAS LOOSER"
            in close["scope"]
            and "THE STRONG-COUPLING REGION IS ABSORBING" in close["scope"]
            and "THAT HYPOTHESIS IS NOT PROVED HERE AND NOTHING HERE WEAKENS IT"
            in close["scope"]
            and "IT IS THE REMAINING PHYSICS AND IT IS OPEN" in close["scope"]
            and "THE EARLIER CONDITIONAL SCOPES STAND UNCHANGED" in close["scope"]
            and close["dependencies"] == "YM4-TIGHT-R102,YM4-SHARP-R103,YM4-WEAKER-R104,YM4-CLUSTER-R105,YM4-LEVELS-R106,YM4-CHARS-R107,YM4-BLOCK-R108,YM4-FOUR-R109,YM4-27",
            "close_scope")
    require("REVIEW110_CLOSE|date=2026-12-24|class=CORRECTION_AND_COMPOSITION" in text
            and "the_threshold_used_was_LOOSER_than_the_registered_one=YES|nothing_fails=YES" in text
            and "corrected_requirement=3244683/16000000|region_is_absorbing=YES" in text
            and "hypothesis_proved_here=NO|hypothesis_weakened_here=NO" in text
            and "this_is_the_remaining_physics_and_it_is_OPEN=YES" in text,
            "review_110_summary_missing")
    four = rows["YM4-FOUR-R109"]
    require(four["status"] == "DRAFT_CHECKED"
            and four["scope"].startswith("THE FOUR-DIMENSIONAL COMPUTATION: ")
            and "SIX PLAQUETTES TO A LINK" in four["scope"]
            and "TWENTY neighbours through a shared link" in four["scope"]
            and "MEETS THE REQUIREMENT AT EVERY COUPLING TESTED" in four["scope"]
            and "THE CONVERGENCE CRITERION IS SUFFICIENT AND CRUDE" in four["scope"]
            and "THE STRONG-COUPLING REGIME AND NOT THE BARE COUPLING" in four["scope"]
            and "THE POLYMER MACHINERY IS USED AND NOT REPROVED" in four["scope"]
            and "THIS DOES NOT REACH THE CONTINUUM" in four["scope"]
            and four["dependencies"] == "YM4-BLOCK-R108",
            "four_scope")
    require("REVIEW109_FOUR|date=2026-12-24|class=THE_FOUR_DIMENSIONAL_COMPUTATION" in text
            and "animals=1,20,458,11132|fuss_catalan_bounds=1,20,590,20540" in text
            and "ratio_bound=54" in text
            and "criterion=SUFFICIENT_AND_CRUDE" in text
            and "polymer_machinery=USED_NOT_REPROVED" in text
            and "reaches_the_continuum=NO" in text,
            "review_109_summary_missing")
    blockr = rows["YM4-BLOCK-R108"]
    require(blockr["status"] == "DRAFT_CHECKED"
            and blockr["scope"].startswith("COMPUTATION OF THE LAST INPUT: ")
            and "CAN BE COMPUTED RATHER THAN ASSUMED" in blockr["scope"]
            and "EVERY GROUP INTEGRAL BECOMES RATIONAL ARITHMETIC" in blockr["scope"]
            and "ASSERTED IN THE PROGRAM AND NOT MERELY PRINTED" in blockr["scope"]
            and "THE BLOCKING COMPUTED HERE IS DECIMATION ALONG ONE DIRECTION" in blockr["scope"]
            and "IS NOT COMPUTED HERE" in blockr["scope"]
            and "DISCHARGED IN A MODEL AND NOT FOR FOUR-DIMENSIONAL YANG-MILLS" in blockr["scope"]
            and blockr["dependencies"] == "YM4-CHARS-R107",
            "block_scope")
    require("REVIEW108_BLOCK|date=2026-12-24|class=COMPUTATION_OF_THE_LAST_INPUT" in text
            and "method=THE_CHARACTER_EXPANSION" in text
            and "departure_at_coupling_one_half=9131/1000000" in text
            and "|requirement=3436565/16000000|meets_the_requirement_at_every_coupling_tested="
            "YES_AND_ASSERTED" in text
            and "four_dimensional_blocking_of_the_wilson_action=NOT_COMPUTED_HERE" in text
            and "discharged_in_a_model_not_for_four_dimensional_yang_mills=YES" in text,
            "review_108_summary_missing")
    chars = rows["YM4-CHARS-R107"]
    require(chars["status"] == "DRAFT_CHECKED"
            and chars["scope"].startswith("DISCHARGE OF STRUCTURAL HYPOTHESES: ")
            and "THE CHARACTER GRADING OF SU(2)" in chars["scope"]
            and "EVERY LINK LIES IN EXACTLY FOUR PLAQUETTES" in chars["scope"]
            and "WHATEVER N IS" in chars["scope"]
            and "BETA IS COMPUTED AND NOT ASSUMED" in chars["scope"]
            and "FOR THE SINGLE-PLAQUETTE MODEL AND NOT FOR THE BLOCKED WEIGHT ITSELF"
            in chars["scope"]
            and "THIS DISCHARGES RATHER THAN REDUCES BUT IT DOES NOT CLOSE THE PROBLEM"
            in chars["scope"]
            and chars["dependencies"] == "YM4-LEVELS-R106",
            "chars_scope")
    require("REVIEW107_CHARS|date=2026-12-24|class=DISCHARGE_OF_STRUCTURAL_HYPOTHESES" in text
            and "grading=THE_CHARACTER_GRADING_OF_SU2" in text
            and "every_link_lies_in_exactly_four_plaquettes=YES" in text
            and "terms_acting=AT_MOST_FOUR_M_WHATEVER_N_IS" in text
            and "beta=COMPUTED_NOT_ASSUMED" in text
            and "discharges_rather_than_reduces=YES" in text,
            "review_107_summary_missing")
    levels = rows["YM4-LEVELS-R106"]
    require(levels["status"] == "DRAFT_CHECKED"
            and levels["scope"].startswith("PROOF OF A HYPOTHESIS: ")
            and "THIS PROVES IT" in levels["scope"]
            and "A SCHUR COMPLEMENT APPLIED TWICE" in levels["scope"]
            and "QUADRATIC IN THE COUPLING" in levels["scope"]
            and "NO EIGENVALUE IS EVER COMPUTED" in levels["scope"]
            and "ARE NOT PROVED HERE FOR THE BLOCKED SU(2) TRANSFER OPERATOR" in levels["scope"]
            and "EACH STRICTLY WEAKER AND NONE DISCHARGED" in levels["scope"]
            and levels["dependencies"] == "YM4-CLUSTER-R105",
            "levels_scope")
    require("REVIEW106_LEVELS|date=2026-12-24|class=PROOF_OF_A_HYPOTHESIS" in text
            and "engine=A_SCHUR_COMPLEMENT_APPLIED_TWICE" in text
            and "bound_is=QUADRATIC_NOT_LINEAR" in text
            and "eigenvalues_computed=NONE" in text
            and "volume_tolerance=217841499/1000000_AGAINST_64/100" in text
            and "|proved_here=NO|weaker_than_the_old_open_input=YES|closes_the_open_problem=NO"
            in text,
            "review_106_summary_missing")
    cluster = rows["YM4-CLUSTER-R105"]
    require(cluster["status"] == "DRAFT_CHECKED"
            and cluster["scope"].startswith("REPLACEMENT OF AN ESTIMATE: ")
            and "THE TRIANGLE INEQUALITY OVER THE" in cluster["scope"]
            and "IS TIGHT FOR THE SPREAD" in cluster["scope"]
            and "ONLY ON THE LOW-LYING SPECTRUM" in cluster["scope"]
            and "NO CAP AT ALL ON THE TOTAL ACROSS THE SLICE" in cluster["scope"]
            and "IS THE NEW OPEN INPUT AND IS NOT PROVED HERE" in cluster["scope"]
            and "REPLACES ONE OPEN PROBLEM BY A WEAKER OPEN PROBLEM AND DOES NOT CLOSE IT"
            in cluster["scope"]
            and cluster["dependencies"] == "YM4-WEAKER-R104",
            "cluster_scope")
    require("REVIEW105_CLUSTER|date=2026-12-24|class=REPLACEMENT_OF_AN_ESTIMATE" in text
            and "triangle_is_tight_for_the_spread=YES" in text
            and "volume_factor_now_multiplies=THE_SPECTRAL_TAIL_ONLY" in text
            and "cap_on_the_total_across_the_slice=NONE" in text
            and "proved_here=NO" in text
            and "closes_the_open_problem=NO" in text,
            "review_105_summary_missing")
    weaker = rows["YM4-WEAKER-R104"]
    require(weaker["status"] == "DRAFT_CHECKED"
            and weaker["scope"].startswith("CORRECTION AND WEAKENING: ")
            and "COROLLARY H2 OF YM4-BOUND-R101 IS WITHDRAWN" in weaker["scope"]
            and "THE EXPONENTIAL IS NOT OPERATOR MONOTONE" in weaker["scope"]
            and "NO CONCLUSION OF THOSE THREE NODES CHANGES" in weaker["scope"]
            and "THE COMPARISON HAS TO BE TWO-SIDED" in weaker["scope"]
            and weaker["dependencies"] == "YM4-BOUND-R101,YM4-TIGHT-R102,YM4-SHARP-R103",
            "weakening_scope")
    require("REVIEW104_WEAKER|date=2026-12-24|class=CORRECTION_AND_WEAKENING" in text
            and "corrects=COROLLARY_H2_OF_YM4-BOUND-R101" in text
            and "hypothesis_now=TWO_SIDED_EIGENVALUE_COMPARISON" in text
            and "two_sidedness=CERTIFIED_BY_A_CONTROL" in text
            and "cases_outside_the_old_hypothesis=869_of_1185" in text
            and "conclusions_of_YM4-BOUND-R101_YM4-TIGHT-R102_YM4-SHARP-R103=UNCHANGED" in text,
            "review_104_summary_missing")
    sharp = rows["YM4-SHARP-R103"]
    require(sharp["status"] == "DRAFT_CHECKED"
            and sharp["scope"].startswith("SHARPENING AND POSITIVITY: ")
            and "DISCHARGES THE POSITIVITY HYPOTHESIS" in sharp["scope"]
            and "THE TIME-LOCAL TRANSFER REPRESENTATION STILL STANDS" in sharp["scope"]
            and "A SEVENTEEN PER CENT GAIN AND NOT A LARGE FACTOR" in sharp["scope"]
            and sharp["dependencies"] == "YM4-TIGHT-R102",
            "sharpening_scope")
    require("REVIEW103_SHARP|date=2026-12-24|class=SHARPENING_AND_POSITIVITY" in text
            and "still_standing=THE_TIME_LOCAL_TRANSFER_REPRESENTATION" in text
            and "reflection_positivity_kept=96_of_96" in text,
            "review_103_summary_missing")
    require("REVIEW98_LAWS|date=2026-12-24|class=LAWS_CLOSED" in text
            and "M5_odd_first_exponent=NOT_COVERED" in text
            and "YM4-MATRIX-R96_scope_unchanged=YES" in text,
            "review_98_summary_missing")
    require("REVIEW97_LANDING_COST|date=2026-12-24|class=LANDING_COST" in text
            and "measurement=FLOATING_POINT_OUTSIDE_THE_CERTIFICATE_PATH" in text
            and "one_spacing_is_not_all_spacings=YES" in text
            and "R94_stays=CONDITIONAL" in text
            and "status_promotion=NONE" in text,
            "review_97_summary_missing")
    require("REVIEW82_BOX|date=2026-12-23|class=PROOF_CANDIDATE" in text
            and "review=AI|owner_read=RECORDED_20261229|external_review=NONE" in text
            and "checked_endpoint=17/50_UNCHANGED" in text,
            "review_82_summary_missing")
    require("REVIEW85_BOX|date=2026-12-23|class=PROOF_CANDIDATE" in text
            and "builds_on=YM4-BOX-R82" in text
            and "owner_read=RECORDED_20261223|external_review=NONE" in text,
            "review_85_summary_missing")
    require("REVIEW88_BOX|date=2026-12-23|class=PROOF_CANDIDATE" in text
            and text.count("|review=AI|second_reader=AI_AGENT_OF_THE_SAME_KIND_20261229"
                           "|owner_read=NOT_RECORDED|external_review=NONE") == 3,
            "review_88_summary_missing")
    require("REVIEW90_BOX|date=2026-12-23|class=PROOF_CANDIDATE" in text
            and "builds_on=YM4-BOX-R82,YM4-BOX-R85,YM4-BOX-R88" in text
            and text.count("review=SELF_CHECK_BY_AI_AUTHOR|second_reviewer=NONE"
                           "|owner_read=NOT_RECORDED|external_review=NONE") == 1,
            "review_90_summary_missing")
    require("REVIEW89_BRIDGE|date=2026-12-23|class=CONDITIONAL" in text
            and "node=YM4-BRIDGE-R89|hypothesis=OPEN" in text,
            "review_89_summary_missing")
    require("REVIEW91_BOX|date=2026-12-24|class=PROOF_CANDIDATE" in text
            and "builds_on=YM4-BOX-R82,YM4-BOX-R85,YM4-BOX-R88,YM4-BOX-R90" in text,
            "review_91_summary_missing")
    require("REVIEW92_MATCH|date=2026-12-24|class=CONDITIONAL" in text
            and "source=READ_NOT_COMPILED|hypothesis=OPEN" in text,
            "review_92_summary_missing")
    require("REVIEW93_BOX|date=2026-12-24|class=PROOF_CANDIDATE" in text
            and "|review=AI|second_reader=AI_AGENT_OF_THE_SAME_KIND_20261229"
                "|owner_read=REPORTED_20261224|external_review=NONE" in text,
            "review_93_summary_missing")
    require("REVIEW94_LANDING|date=2026-12-24|class=CONDITIONAL" in text
            and "node=YM4-LANDING-R94|carries=BOX_NUMBER_TO_4_SITES_PER_SIDE" in text
            and "exact_form=IDENTITY_PROVES_NOTHING" in text
            and "proves_H(l)=NO|proves_mass_gap=NO|hypothesis=OPEN" in text,
            "review_94_summary_missing")
    require("REVIEW95_CERT|date=2026-12-24|class=CERTIFICATES" in text
            and "arithmetic=INTEGER_ONLY|solver=NONE" in text
            and "not_covered=REDUCTIONS_TO_THE_CORES" in text
            and "status_promotion=NONE" in text,
            "review_95_summary_missing")
    require("REVIEW96_MATRIX|date=2026-12-24|class=MATRIX_LAWS" in text
            and "checked_on_instances_only=POWER_SUMS,HOLDER,TRACE_CONVEXITY" in text
            and "instances_are_not_a_proof=YES" in text
            and "status_promotion=NONE" in text,
            "review_96_summary_missing")
    # A reading that the owner reports is recorded as reported. Without a name and written
    # comments it does not count as an external review.
    require("REPORTED_READING|date=2026-12-23|reported_by=OWNER" in text
            and "name=NOT_GIVEN|written_comments=NONE"
                "|covers=REVIEW88,REVIEW89,REVIEW90|" in text
            and "counts_as_external_review=NO" in text,
            "reported_reading_summary")
    return rows


def verify_no_runtime_code(page):
    lower = page.lower()
    require("<script" not in lower, "script_in_atlas")
    require("javascript:" not in lower, "javascript_scheme_in_atlas")
    require("onload=" not in lower, "runtime_handler_in_atlas")
    require("onerror=" not in lower, "runtime_handler_in_atlas")


def quaternion_mul(a, b):
    w, x, y, z = a
    bw, bx, by, bz = b
    return (
        rsub(rsub(rsub(rmul(w, bw), rmul(x, bx)), rmul(y, by)),
             rmul(z, bz)),
        radd(rsub(radd(rmul(w, bx), rmul(x, bw)), rmul(z, by)),
             rmul(y, bz)),
        radd(radd(rsub(rmul(w, by), rmul(x, bz)), rmul(y, bw)),
             rmul(z, bx)),
        radd(rsub(radd(rmul(w, bz), rmul(x, by)), rmul(y, bx)),
             rmul(z, bw)),
    )


def quaternion_inverse(a):
    return a[0], rneg(a[1]), rneg(a[2]), rneg(a[3])


def quaternion_equal(a, b):
    return all(req(x, y) for x, y in zip(a, b))


def quaternion_product(items):
    result = rat(1), rat(0), rat(0), rat(0)
    for item in items:
        result = quaternion_mul(result, item)
    return result


def exact_jacobian_su2_fixture():
    # Reconstruct the source's fixed rational quaternion example, no remote
    # code executed, and prove Wilson trace algebra on the same inputs.
    links = (
        (rat(3, 5), rat(4, 5), rat(0), rat(0)),
        (rat(5, 13), rat(0), rat(12, 13), rat(0)),
        (rat(8, 17), rat(0), rat(0), rat(15, 17)),
        (rat(0), rat(1), rat(0), rat(0)),
    )
    gauges = (
        (rat(4, 5), rat(3, 5), rat(0), rat(0)),
        (rat(12, 13), rat(0), rat(5, 13), rat(0)),
        (rat(15, 17), rat(0), rat(0), rat(8, 17)),
        (rat(0), rat(0), rat(1), rat(0)),
    )
    for q in links + gauges:
        norm = rat(0)
        for t in q:
            norm = radd(norm, rmul(t, t))
        require(req(norm, rat(1)), "nonunit_SU2_quaternion")
    original = quaternion_product(links)
    transformed = quaternion_product(tuple(
        quaternion_mul(quaternion_mul(gauges[i], links[i]),
                       quaternion_inverse(gauges[(i + 1) % 4]))
        for i in range(4)))
    conjugate = quaternion_mul(
        quaternion_mul(gauges[0], original),
        quaternion_inverse(gauges[0]))
    require(quaternion_equal(transformed, conjugate),
            "finite_SU2_gauge_conjugacy")
    require(req(original[0], transformed[0]),
            "Wilson_scalar_conjugacy")
    # Tr(U)Tr(V) = Tr(UV) + Tr(U V^-1), unnormalized SU2 traces.
    u, v = links[0], links[1]
    tr_left = rmul(rmul(rat(2), u[0]), rmul(rat(2), v[0]))
    tr_right = radd(
        rmul(rat(2), quaternion_mul(u, v)[0]),
        rmul(rat(2), quaternion_mul(u, quaternion_inverse(v))[0]),
    )
    require(req(tr_left, tr_right), "SU2_single_trace_closure")
    wrong = quaternion_product((links[0], quaternion_inverse(links[1]),
                                links[2], links[3]))
    require(not quaternion_equal(wrong, original),
            "orientation_negative_control")
    print("ATLAS4D_SU2|source=JACOBIAN_EXACT_RATIONAL_FIXTURE"
          "|gauge_conjugacy=PASS|quaternion_and_traces=PASS"
          "|SU2_loop_identity=PASS|Haar_integral=NOT_CLAIMED|json=0")


def atlas_provenance():
    folder = Path("docs") / "certificate-atlas"
    hbp = (folder / "ATLAS-INDEX.hbp").read_text(encoding="utf-8")
    manifest = (folder / "certificates.json").read_text(encoding="utf-8")
    page = (folder / "index.html").read_text(encoding="utf-8")
    overview = (folder / "overview.svg").read_text(encoding="utf-8")
    ledger = (folder / "BRIDGE-LEDGER.md").read_text(encoding="utf-8")
    help_text = (folder / "OPEN-3D-VIEWER.md").read_text(encoding="utf-8")

    records = hbp_nodes(hbp)
    verify_no_runtime_code(page)
    require(page.count('<svg class="pane ') == 12,
            "four_views_times_three_cameras")
    require(page.count('<article class="entry" id="') == 234,
            "rendered_source_cards_mismatch")
    for view in ("proof", "wilson", "cutoff", "bridges"):
        for angle in ("0", "1", "2"):
            require('class="pane ' + view + ' a' + angle + '"' in page,
                    "missing_camera_" + view + angle)
    for uid, row in records.items():
        require('id="' + uid + '"' in page,
                "no_clickable_record_" + uid)
        require(row["source"] in manifest,
                "lost_source_in_machine_manifest_" + uid)
        require('"id": "' + uid + '"' in manifest,
                "lost_proof_node_in_json_" + uid)
    for uid in sorted(records):
        if uid.startswith("YM4-Q"):
            require('href="#' + uid + '"' in page,
                    "open_work_not_clickable_" + uid)
            require(uid in ledger, "open_gate_absent_from_ledger_" + uid)
    for uid in ("YM4-WT01", "YM4-WC01", "YM4-WV01",
                "YM4-WG01", "YM4-WG02", "YM4-WG03", "YM4-WG04",
                "YM4-WG05", "YM4-WG06", "YM4-WG07", "YM4-WG08",
                "YM4-WG09-ORBIT", "YM4-WG09-HAAR", "YM4-WG09-SPIN",
                "YM4-WG09-ORDER", "YM4-VOL01"):
        require('href="#' + uid + '"' in page,
                "missing_clickable_3d_node_" + uid)
        require(page.count('href="#' + uid + '"') >= 12,
                "missing_new_node_in_some_camera_" + uid)
    require(overview.count("index.html#YM4-WG09-ORDER") == 4
            and overview.count("index.html#YM4-VOL01") == 4,
            "four_overview_panels_not_reconciled")
    for artifact in (
        "YM4-WG09-FULL-OPERATOR-FINITE-BETA-20261121.hbp",
        "YM4-WG09-INDEPENDENT-SPIN-ENUM-20261121.hbp",
        "YM4-WG09-SECOND-THIRD-EXACT-LOCAL-RECEIPT-20261121.hbp",
        "YM4-WG09-STRUCTURAL-PILOT-20261121.hbp",
        "ym4_su2_wg09_full_operator_remainder.py",
        "ym4_su2_wg09_independent_spin_enumeration.py",
        "NOTE-YM4-VOL01-VOLUME-SLOPE-OBSTRUCTION-20261122.md",
    ):
        require(artifact in manifest, "missing_atlas_source_" + artifact)
    require('"curated_records": 234' in manifest
            and '"resource_files": 3326' in manifest
            and '"pr_events": 359' in manifest,
            "machine_manifest_totals_mismatch")
    volume_note = (folder / "NOTE-YM4-VOL01-VOLUME-SLOPE-OBSTRUCTION-20261122.md").read_text(encoding="utf-8")
    require("volume_L_ge3_first_two_plaquette_coefficients=SCALAR" in hbp,
            "VOL01_second_order_not_in_proof_index")
    require("tfrac14" in volume_note
            and "third-order connected" in volume_note,
            "VOL01_exact_cancellation_note_unlinked")
    require("All L>=3 plaquette-band first variation zero and vacuum-reduced second-order matrix scalar" in manifest,
            "VOL01_manifest_not_reconciled")
    require("YM4-VOL02" in records and
            records["YM4-VOL02"]["status"] == "DRAFT_CHECKED",
            "VOL02_proof_status_missing")
    require(page.count('href="#YM4-VOL02"') >= 12,
            "VOL02_not_visible_in_all_3d_views")
    require(overview.count("index.html#YM4-VOL02") == 4,
            "VOL02_four_panel_link_missing")
    require("PREDICT-YM4-VOL02-THIRD-MAGNETIC-SELECTION-20261122.hbp"
            in manifest and "ym4_su2_vol02_third_parity.py" in manifest,
            "VOL02_prediction_and_independent_replay_missing")
    require("first_possible_nonscalar=FOURTH" in hbp
            and "volume_uniform_mass_gap=OPEN" in hbp,
            "VOL02_scope_boundary_missing")
    for uid in ("YM4-VOL03", "EXT-NS-CELL"):
        require(uid in records and page.count('href="#' + uid + '"') >= 12,
                "missing_new_pinned_3D_certificate_" + uid)
        require(overview.count('href="index.html#' + uid + '"') == 4,
                "new_external_or_cube_4panel_node_missing_" + uid)
    require("YM4-VOL03-CUBE-HAAR-TREE-20261122.hbp" in manifest
            and "ym4_su2_vol03_cube_haar_cell_tree.py" in manifest
            and "lean/comparator-cell-layer.json" in manifest,
            "VOL03_and_upstream_Lean_sources_not_pinned")
    require("six_face_Haar=1/16" in hbp and
            "isolated_cube_norm_all_L_ge3=5/128" in hbp and
            "raw_fourth_cube_W=1/256" in hbp and
            "numerical_certificate=UNAVAILABLE" in hbp and
            "global_physical_Feshbach=OPEN" in hbp,
            "VOL03_local_vs_external_scope_not_closed")
    require("cube_only_matrix_norm=5/128" in (folder / "YM4-VOL03-CUBE-HAAR-TREE-20261122.hbp").read_text(encoding="utf-8"),
            "cube_only_norm_missing_from_frozen_receipt")
    for uid in ("YM4-VOL04", "YM4-VOL04-AUDIT"):
        require(uid in records and page.count('href="#' + uid + '"') >= 12,
                "VOL04_missing_live_3d_node_" + uid)
        require(overview.count('href="index.html#' + uid + '"') == 4,
                "VOL04_missing_four_panel_card_" + uid)
    require("YM4-VOL04-COMPLETE-FOURTH-SCHUR-20261122.hbp" in manifest
            and "YM4-VOL04-INDEPENDENT-QUARTIC-PARITY-20261122.hbp" in manifest
            and "ym4_su2_vol04_full_fourth_schur.py" in manifest
            and "ym4_su2_vol04_independent_parity_audit.py" in manifest,
            "VOL04_exact_and_cleanroom_provenance_missing")
    require("Q4_uniform_L_ge3_norm=7/48" in hbp and
            "beta5_remainder_uniform_in_L=OPEN" in hbp and
            "within_band_splitting_upper=55/(32L2)" in hbp,
            "VOL04_full_coefficient_vs_uniform_beta_scope_error")
    for uid in ("YM4-VOL05", "YM4-VOL05-GEOM"):
        require(uid in records and page.count('href="#' + uid + '"') >= 12,
                "VOL05_missing_new_view_node_" + uid)
        require(overview.count('href="index.html#' + uid + '"') == 4,
                "VOL05_missing_exact_four_panel_href_" + uid)
    require("YM4-VOL05-WILSON-SPECTRAL-SUPPORT-20261122.hbp" in manifest
            and "ym4_su2_vol05_wilson_spectral_support.py" in manifest,
            "VOL05_source_and_HBP_not_pinned")
    require("Wilson_visible_ratio_le=9/500" in hbp
            and "total_local_Wilson_weight_ge=247/1000" in hbp
            and "external_Dobrushin_theorem=REQUIRED" in hbp
            and "weak_coupling_scaling=OPEN" in hbp,
            "strong_coupling_channel_promoted_as_continuum_proof")
    for uid in ("YM4-VOL06", "YM4-VOL06-GEOM", "YM4-VOL06-AUDIT"):
        require(uid in records and page.count('href="#' + uid + '"') >= 12,
                "VOL06_missing_one_of_twelve_graph_camera_nodes_" + uid)
        require(overview.count('href="index.html#' + uid + '"') == 4,
                "VOL06_missing_one_of_four_overview_links_" + uid)
    require("YM4-VOL06-FULL-PHYSICAL-GAP-20261122.hbp" in manifest
            and "ym4_su2_vol06_full_spectrum.py" in manifest
            and "NOTE-YM4-VOL06-FULL-PHYSICAL-STRONG-COUPLING-GAP-20261122.md" in manifest,
            "VOL06_original_frozen_sources_missing")
    require("YM4-VOL06-INDEPENDENT-ANALYTIC-AUDIT-20261122.md" in manifest
            and "finite_bare_strong_coupling=RECONSTRUCTION_PASS" in hbp,
            "VOL06_review_not_source_indexed")
    require("all_physical_transfer_ratio_le=9/500" in hbp
            and "external_Dobrushin_transfer_audit=REQUIRED" in hbp
            and "11_continuum_gates=OPEN" in hbp,
            "VOL06_conditional_strong_coupling_scope_missing")
    for uid in ("YM4-VOL07", "YM4-VOL07-RATE"):
        require(uid in records and page.count('href="#' + uid + '"') >= 12,
                "VOL07_missing_one_of_twelve_views_" + uid)
        require(overview.count('href="index.html#' + uid + '"') == 4,
                "VOL07_missing_one_of_four_overview_links_" + uid)
    require("YM4-VOL07-PHYSICAL-BLOCK-RATE-20261122.hbp" in manifest
            and "ym4_su2_vol07_block_rate.py" in manifest
            and "NOTE-YM4-VOL07-PHYSICAL-BLOCK-GAP-CRITERION-20261122.md" in manifest,
            "VOL07_exact_provenance_missing")
    require("mass_floor=-log_q_over_ab" in hbp
            and "SU2_weak_block_influence=OPEN" in hbp
            and "11_original_gates=OPEN" in hbp,
            "VOL07_conditional_rate_promoted_as_physics")
    for uid in ("YM4-VOL08", "YM4-VOL08-TV", "YM4-VOL08-AUDIT"):
        require(uid in records and page.count('href="#' + uid + '"') >= 12,
                "VOL08_missing_one_of_twelve_views_" + uid)
        require(overview.count('href="index.html#' + uid + '"') == 4,
                "VOL08_missing_one_of_four_overview_links_" + uid)
    require("YM4-VOL08-WILSON-STAR-20261122.hbp" in manifest
            and "ym4_su2_vol08_wilson_star.py" in manifest
            and "NOTE-YM4-VOL08-ORIGINAL-SU2-WILSON-STAR-20261122.md" in manifest
            and "YM4-VOL08-HAAR-BY-PARTS-INDEPENDENT-AUDIT-20261122.md" in manifest,
            "VOL08_original_SU2_Haar_provenance_missing")
    require("one_external_link_changed=YES" in hbp
            and "same_gauge_invariant_plaquette_TV_ge=29/36" in hbp
            and "weak_coupling_physical_cube=OPEN" in hbp
            and "11_original_gates=OPEN" in hbp,
            "VOL08_original_SU2_boundary_obstruction_promoted_as_cube")
    for uid in ("YM4-VOL09", "YM4-VOL09-AUDIT"):
        require(uid in records and page.count('href="#' + uid + '"') >= 12,
                "VOL09_missing_one_of_twelve_views_" + uid)
        require(overview.count('href="index.html#' + uid + '"') == 4,
                "VOL09_missing_one_of_four_overview_links_" + uid)
    require("YM4-VOL09-PERIODIC-GOOD-STAR-20261122.hbp" in manifest
            and "ym4_su2_vol09_periodic_good_star.py" in manifest
            and "NOTE-YM4-VOL09-PERIODIC-GOOD-STAR-FREQUENCY-20261122.md" in manifest
            and "YM4-VOL09-KL-PERIODIC-GOOD-STAR-AUDIT-20261122.md" in manifest,
            "VOL09_original_SU2_good_star_provenance_missing")
    require("volume_independent=YES" in hbp
            and "bad_star_probability_le=2000/59049" in hbp
            and "arbitrary_exterior_cube=OPEN" in hbp
            and "11_original_gates=OPEN" in hbp,
            "VOL09_periodic_equilibrium_promoted_as_all_boundary_cube")
    for uid in ("YM4-VOL10-BOX", "YM4-VOL10-ISLAND", "YM4-VOL10-AUDIT"):
        require(uid in records and page.count('href="#' + uid + '"') >= 12,
                "VOL10_missing_one_of_twelve_cameras_" + uid)
        require(overview.count('href="index.html#' + uid + '"') == 4,
                "VOL10_missing_one_of_four_overview_panels_" + uid)
    require("YM4-VOL10-BAD-ISLAND-20261122.hbp" in manifest
            and "ym4_su2_vol10_bad_island.py" in manifest
            and "NOTE-YM4-VOL10-BAD-ISLAND-CRITERION-20261122.md" in manifest
            and "YM4-VOL10-ORIGINAL-SU2-BOX-ISLAND-AUDIT-20261122.md" in manifest,
            "VOL10_original_SU2_box_and_island_sources_missing")
    require("any_bad_probability_le=16064/531441" in hbp
            and "number_bad_stars_le=4_times_number_defective_plaquettes" in hbp
            and "joint_independent_star_rho=OPEN" in hbp
            and "arbitrary_exterior_cube=OPEN" in hbp
            and "11_original_gates=OPEN" in hbp,
            "VOL10_false_independent_bad_island_or_continuum_promotion")
    for uid in ("YM4-VOL11-HAAR", "YM4-VOL11-JOINT", "YM4-VOL11-AUDIT"):
        require(uid in records and page.count('href="#' + uid + '"') >= 12,
                "VOL11_missing_twelve_camera_source_" + uid)
        require(overview.count('href="index.html#' + uid + '"') == 4,
                "VOL11_missing_four_overview_panels_" + uid)
    require("YM4-VOL11-SEPARATED-DEFECTS-20261122.hbp" in manifest
            and "ym4_su2_vol11_separated_defects.py" in manifest
            and "NOTE-YM4-VOL11-SEPARATED-DEFECTS-20261122.md" in manifest
            and "YM4-VOL11-HAAR-JOINT-INDEPENDENT-AUDIT-20261122.md" in manifest,
            "VOL11_source_pinned_original_SU2_Haar_and_joint_missing")
    require("joint_four_good_exteriors_lt=1/10power24" in hbp
            and "pstar_le=11456/43046721" in hbp
            and "factor2_improvement=YES" in hbp
            and "no_shared_plaquette=REQUIRED" in hbp
            and "independent_bad_star_joint_rho=OPEN" in hbp
            and "physical_size_cube=OPEN" in hbp
            and "11_original_gates=OPEN" in hbp,
            "VOL11_conditional_good_exterior_falsely_promoted_as_full_cube")
    for uid in ("YM4-VOL12-A", "YM4-VOL12-B", "YM4-VOL12-C",
                "YM4-VOL12-D", "YM4-VOL12-E"):
        require(records[uid]["status"] == "DRAFT_CHECKED", "VOL12_scope_" + uid)
        require(page.count('href="#' + uid + '"') >= 12, "VOL12_camera_" + uid)
        require(overview.count('href="index.html#' + uid + '"') == 4,
                "VOL12_overview_" + uid)
    require("boundary_conditioned=OPEN" in hbp and "animal_base=72" in hbp
            and "multiscale=OPEN" in hbp, "VOL12_scope_boundary")
    require("YM4-VOL12-CHESSBOARD-CLUSTERS-20261124.hbp" in manifest
            and "PREDICT-YM4-VOL12-CHESSBOARD-CLUSTERS-20261124.hbp" in manifest,
            "VOL12_frozen_sources")
    for uid in VOL14_NODES:
        require(page.count('href="#' + uid + '"') >= 12, "VOL14_camera_" + uid)
        require(overview.count('href="index.html#' + uid + '"') == 4,
                "VOL14_overview_" + uid)
    for artifact in VOL14_SOURCES:
        require(artifact in manifest, "VOL14_source_not_pinned_" + artifact)
    require("|D3N=CONDITIONAL|" in hbp and "|relative_floor_D3=OPEN|" in hbp
            and "|background_uniform_signed_locality=OPEN|" in hbp
            and "|kappa_le=2592/2303|" in hbp
            and "|multiscale=OPEN|external_human_review=OPEN|"
            "11_original_gates=OPEN|" in hbp, "VOL14_scope_boundary")
    require("|2Haug_minus_Href_ge=1/128|" in hbp
            and "|Haug_ge_half_Href_full_tangent=AT_FIXTURES|" in hbp
            and "|uniform_relative_floor=OPEN|" in hbp, "VOL14_D3I_scope_boundary")
    require("ATLAS4D|VOL14_D3K|fixtures=delta_1/30,1/36|operator=H_ref|t=11/10|Re(W_H_W^-1)_ge=1/150|" in hbp
            and "ATLAS4D|VOL14_D3O|fixtures=delta_1/30,1/36|operator=H_aug|t=11/10|Re(W_H_W^-1)_ge=1/150|" in hbp
            and "|exact_stationary_transfer_D3J=OPEN|uniform_background_floor=OPEN|" in hbp,
            "VOL14_D3K_D3O_scope_boundary")
    require("ATLAS4D|VOL14_D3P|field=gopt_v4_rational_D=2^40|operator=H_aug|t=21/20|Re(W_H_W^-1)_ge=1/300|" in hbp
            and "|other_backgrounds=OPEN|rate_t11/10=OPEN|exact_stationary_point=OPEN|uniform_background_floor=OPEN|" in hbp,
            "VOL14_D3P_scope_boundary")
    require("ATLAS4D|REBASELINE|date=2026-12-05|" in hbp
            and "|existence_reviewed_here=NO|" in hbp
            and "|mass_gap_target=YM4-Q10=OPEN|" in hbp
            and "|critical_open=YM4-Q07,YM4-Q08,YM4-Q10|" in hbp
            and "|retired=YM4-Q11|" in hbp, "rebaseline_scope_boundary")
    require("319ecd5274241200b27bb5b143a59133fd670ea6" in manifest
            and "319ecd5274241200b27bb5b143a59133fd670ea6" in page,
            "existence_assessment_not_pinned")
    well_formed_markup(overview)
    # Nodes outside the 3D projection live in one tidy tray per view, never
    # as loose overlays inside the plot area (fixed 2026-12-04).
    tray = '<g role="group" aria-label="Certificate tracks outside the 3D projection"'
    require(page.count(tray) == 12 and overview.count(tray) == 4
            and 'class="wg09-updates"' not in page, "certificate_tray_layout")
    for uid in DECEMBER_20_INTERNAL + DECEMBER_21_INTERNAL:
        require(overview.count('href="index.html#' + uid + '"') == 4,
                "overview_tray_node_missing_" + uid)
    for uid in VOL14_NODES + DECEMBER_19_INTERNAL + DECEMBER_19_EXTERNAL + \
            DECEMBER_20_INTERNAL + DECEMBER_21_INTERNAL + (
            "YM4-WT01", "YM4-WG09-ORDER", "YM4-VOL01", "YM4-VOL12-E",
            "EXT-NS-CELL"):
        for chunk in page.split(tray)[1:]:
            require('href="#' + uid + '"' in chunk.split("</g>")[0],
                    "tray_node_missing_" + uid)
    require("first_neutral_Wilson_weight_fixed_L2=FINITE_PASS"
            in hbp and "uniform_volume_Wilson_weight=OPEN" in hbp,
            "fixed_volume_vs_continuum_scope_mismatch")
    require("EXT-FUSION-6J" in records and "YM4-SW01" in records,
            "new_exact_SU2_spectral_sources_missing")
    require(records["YM4-SW01"]["status"] == "DRAFT_CHECKED",
            "exact_dual_verification_tier")
    require("EXTERNAL-SEARCH-ROUND2-20261121.md" in manifest,
            "external_round2_references_missing")
    require("PREDICT-SPECTRAL-WINDOW-DUAL-20261121.hbp" in manifest,
            "spectral_prediction_not_indexed")
    require("source_cards=76" not in page,
            "runtime_receipts_must_not_be_claimed_in_viewer")
    require("OPEN CERTIFICATES" in page, "no_open_certificates_section")
    require("Certificate" in page, "missing_header")
    require("Finite-universe-Yang-mills" in page,
            "finite_repository_link_missing")
    require("anaxia-research/4Y-M" in ledger,
            "attributed_external_certificates_missing")
    require("2611.00492v1" in ledger, "conditional_Lean_source_missing")
    require("continuum_mass_gap=OPEN" in hbp,
            "wrong_continuum_claim_status")
    require('"pr_events":' in manifest and '"resources":' in manifest,
            "source_audit_incomplete")
    require(overview.startswith("<svg ") and overview.count("<circle ") >= 50,
            "four_panel_overview_unavailable")
    require("raw.githack.com" in help_text,
            "live_viewer_instructions_missing")

    # Negative controls: reject a mathematical status mutation and a broken
    # graph mode; never convert the finite certificate into SU2 continuum.
    failures = 0
    for bad in (
        hbp.replace("id=YM4-Q10|status=OPEN",
                    "id=YM4-Q10|status=FINITE_PASS"),
        hbp.replace("id=YM4-Q11|status=RETIRED",
                    "id=YM4-Q11|status=FINITE_S3"),
        hbp.replace("id=YM4-29|status=EXTERNAL",
                    "id=YM4-29|status=FINITE_PASS"),
        hbp.replace("id=YM4-Q09|status=EXTERNAL",
                    "id=YM4-Q09|status=FINITE_PASS"),
        hbp.replace("id=YM4-27S|status=OPEN",
                    "id=YM4-27S|status=DRAFT_CHECKED"),
        hbp.replace("id=YM4-VOL14-D3I|status=DRAFT_CHECKED",
                    "id=YM4-VOL14-D3I|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL14-D3O|status=DRAFT_CHECKED",
                    "id=YM4-VOL14-D3O|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL14-D3P|status=DRAFT_CHECKED",
                    "id=YM4-VOL14-D3P|status=FINITE_PASS"),
        hbp.replace("id=YM4-WG09-ORDER|status=FINITE_PASS",
                    "id=YM4-WG09-ORDER|status=CONDITIONAL"),
        hbp.replace("id=YM4-VOL01|status=DRAFT_CHECKED",
                    "id=YM4-VOL01|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL03|status=DRAFT_CHECKED",
                    "id=YM4-VOL03|status=FINITE_PASS"),
        hbp.replace("id=EXT-NS-CELL|status=EXTERNAL",
                    "id=EXT-NS-CELL|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL04|status=DRAFT_CHECKED",
                    "id=YM4-VOL04|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL04-AUDIT|status=FINITE_PASS",
                    "id=YM4-VOL04-AUDIT|status=OPEN"),
        hbp.replace("id=YM4-VOL05|status=CONDITIONAL",
                    "id=YM4-VOL05|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL05-GEOM|status=FINITE_PASS",
                    "id=YM4-VOL05-GEOM|status=OPEN"),
        hbp.replace("id=YM4-VOL06|status=CONDITIONAL",
                    "id=YM4-VOL06|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL06-GEOM|status=DRAFT_CHECKED",
                    "id=YM4-VOL06-GEOM|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL06-AUDIT|status=DRAFT_CHECKED",
                    "id=YM4-VOL06-AUDIT|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL07|status=CONDITIONAL",
                    "id=YM4-VOL07|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL07-RATE|status=DRAFT_CHECKED",
                    "id=YM4-VOL07-RATE|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL08|status=DRAFT_CHECKED",
                    "id=YM4-VOL08|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL08-TV|status=DRAFT_CHECKED",
                    "id=YM4-VOL08-TV|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL08-AUDIT|status=DRAFT_CHECKED",
                    "id=YM4-VOL08-AUDIT|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL09|status=DRAFT_CHECKED",
                    "id=YM4-VOL09|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL09-AUDIT|status=DRAFT_CHECKED",
                    "id=YM4-VOL09-AUDIT|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL10-BOX|status=DRAFT_CHECKED",
                    "id=YM4-VOL10-BOX|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL10-ISLAND|status=CONDITIONAL",
                    "id=YM4-VOL10-ISLAND|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL10-AUDIT|status=DRAFT_CHECKED",
                    "id=YM4-VOL10-AUDIT|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL11-HAAR|status=DRAFT_CHECKED",
                    "id=YM4-VOL11-HAAR|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL11-JOINT|status=DRAFT_CHECKED",
                    "id=YM4-VOL11-JOINT|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL11-AUDIT|status=DRAFT_CHECKED",
                    "id=YM4-VOL11-AUDIT|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL14-D3N|status=CONDITIONAL",
                    "id=YM4-VOL14-D3N|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL14-D2S|status=DRAFT_CHECKED",
                    "id=YM4-VOL14-D2S|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOL14-D3M|status=DRAFT_CHECKED",
                    "id=YM4-VOL14-D3M|status=FINITE_PASS"),
        hbp.replace("id=YM4-HARM-UPPER|status=DRAFT_CHECKED",
                    "id=YM4-HARM-UPPER|status=FINITE_PASS"),
        hbp.replace("id=YM4-HARM-LOWER|status=DRAFT_CHECKED",
                    "id=YM4-HARM-LOWER|status=FINITE_PASS"),
        hbp.replace("id=EXT-FINITE-TORUS-BOUND|status=CANDIDATE",
                    "id=EXT-FINITE-TORUS-BOUND|status=EXTERNAL"),
        hbp.replace("id=YM4-HARM-COUL-UPPER|status=DRAFT_CHECKED",
                    "id=YM4-HARM-COUL-UPPER|status=FINITE_PASS"),
        hbp.replace("chain_in_slice=OPEN", "chain_in_slice=CLOSED"),
        hbp.replace("id=YM4-STRONG-R1|status=DRAFT_CHECKED",
                    "id=YM4-STRONG-R1|status=FINITE_PASS"),
        hbp.replace("crossover=OPEN", "crossover=CLOSED"),
        hbp.replace("id=YM4-TRANSFER-R72|status=DRAFT_CHECKED",
                    "id=YM4-TRANSFER-R72|status=FINITE_PASS"),
        hbp.replace("crossover_beta=5/2_OPEN", "crossover_beta=5/2_CLOSED"),
        hbp.replace("id=YM4-PERIODIC-R75|status=DRAFT_CHECKED",
                    "id=YM4-PERIODIC-R75|status=FINITE_PASS"),
        hbp.replace("scope=SPECIAL PERIODIC MODEL, not homogeneous Yang-Mills",
                    "scope=Homogeneous Yang-Mills"),
        hbp.replace("dependencies=YM4-STRONG-R3|",
                    "dependencies=YM4-STRONG-R3,YM4-PERIODIC-R75|"),
        hbp.replace("homogeneous_record=17/50_UNCHANGED",
                    "homogeneous_record=5/2"),
        hbp.replace("id=YM4-PERIODIC-R76|status=DRAFT_CHECKED",
                    "id=YM4-PERIODIC-R76|status=FINITE_PASS"),
        hbp.replace("class=LOCAL_DIAGNOSTIC|node=NONE",
                    "class=PROOF|node=YM4-WALL-R76"),
        hbp.replace("bound_over_exteriors=NO", "bound_over_exteriors=YES"),
        hbp.replace("id=YM4-BOX-R82|status=DRAFT_CHECKED",
                    "id=YM4-BOX-R82|status=FINITE_PASS"),
        hbp.replace("scope=PROOF CANDIDATE: homogeneous", "scope=Homogeneous"),
        hbp.replace("dependencies=YM4-FRAME-L2|",
                    "dependencies=YM4-FRAME-L2,YM4-BOX-R82|"),
        hbp.replace("checked_endpoint=17/50_UNCHANGED",
                    "checked_endpoint=1/2"),
        hbp.replace("id=YM4-BOX-R85|status=DRAFT_CHECKED",
                    "id=YM4-BOX-R85|status=FINITE_PASS"),
        hbp.replace("dependencies=YM4-BOX-R82|", "dependencies=YM4-04|"),
        hbp.replace("dependencies=YM4-FRAME-L2|",
                    "dependencies=YM4-FRAME-L2,YM4-BOX-R85|"),
        hbp.replace("owner_read=RECORDED_20261223|external_review=NONE",
                    "owner_read=RECORDED_20261223|external_review=PASSED"),
        hbp.replace("id=YM4-BOX-R88|status=DRAFT_CHECKED",
                    "id=YM4-BOX-R88|status=FINITE_PASS"),
        hbp.replace("dependencies=YM4-BOX-R82,YM4-BOX-R85|", "dependencies=YM4-04|"),
        hbp.replace("by a separate AI agent of the same kind as the author, which found no error",
                    "by an outside mathematician, who found no error"),
        hbp.replace("review=SELF_CHECK_BY_AI_AUTHOR|second_reviewer=NONE",
                    "review=INDEPENDENT|second_reviewer=PASSED"),
        hbp.replace("id=YM4-BOX-R90|status=DRAFT_CHECKED",
                    "id=YM4-BOX-R90|status=FINITE_PASS"),
        hbp.replace("dependencies=YM4-BOX-R82,YM4-BOX-R85,YM4-BOX-R88|",
                    "dependencies=YM4-04|"),
        hbp.replace("id=YM4-BRIDGE-R89|status=CONDITIONAL",
                    "id=YM4-BRIDGE-R89|status=DRAFT_CHECKED"),
        hbp.replace("the hypothesis is OPEN; not a proof of the mass gap",
                    "the hypothesis is proved"),
        hbp.replace("node=YM4-BRIDGE-R89|hypothesis=OPEN",
                    "node=YM4-BRIDGE-R89|hypothesis=PROVED"),
        hbp.replace("dependencies=YM4-29,YM4-28,YM4-Q07|",
                    "dependencies=YM4-29,YM4-28,YM4-Q07,YM4-BRIDGE-R89|"),
        hbp.replace("class=CONDITIONAL|node=YM4-BRIDGE-R89",
                    "class=PROVED|node=YM4-BRIDGE-R89"),
        hbp.replace("id=YM4-BOX-R91|status=DRAFT_CHECKED",
                    "id=YM4-BOX-R91|status=FINITE_PASS"),
        hbp.replace("dependencies=YM4-BOX-R82,YM4-BOX-R85,YM4-BOX-R88,YM4-BOX-R90|",
                    "dependencies=YM4-04|"),
        hbp.replace("source=READ_NOT_COMPILED|hypothesis=OPEN",
                    "source=COMPILED|hypothesis=OPEN"),
        hbp.replace("REVIEW91_BOX|date=2026-12-24|class=PROOF_CANDIDATE",
                    "REVIEW91_BOX|date=2026-12-24|class=PROVED"),
        hbp.replace("id=YM4-MATRIX-R96|status=DRAFT_CHECKED",
                    "id=YM4-MATRIX-R96|status=FINITE_PASS"),
        hbp.replace("id=YM4-LANDING-COST-R97|status=DRAFT_CHECKED",
                    "id=YM4-LANDING-COST-R97|status=FINITE_PASS"),
        hbp.replace("id=YM4-LAWS-R98|status=DRAFT_CHECKED",
                    "id=YM4-LAWS-R98|status=FINITE_PASS"),
        hbp.replace("id=YM4-CORRECTION-R99|status=DRAFT_CHECKED",
                    "id=YM4-CORRECTION-R99|status=FINITE_PASS"),
        hbp.replace("id=YM4-MODEL-R100|status=DRAFT_CHECKED",
                    "id=YM4-MODEL-R100|status=FINITE_PASS"),
        hbp.replace("id=YM4-BOUND-R101|status=DRAFT_CHECKED",
                    "id=YM4-BOUND-R101|status=FINITE_PASS"),
        hbp.replace("id=YM4-TIGHT-R102|status=DRAFT_CHECKED",
                    "id=YM4-TIGHT-R102|status=FINITE_PASS"),
        hbp.replace("id=YM4-SHARP-R103|status=DRAFT_CHECKED",
                    "id=YM4-SHARP-R103|status=FINITE_PASS"),
        hbp.replace("departures_checked=11|all_meet_the_corrected_requirement=YES"
                    "|smallest_headroom=22",
                    "departures_checked=11|all_meet_the_corrected_requirement=NO"
                    "|smallest_headroom=0"),
        hbp.replace("summed_to=4|honest_limit=192|alpha_unchanged=YES",
                    "summed_to=4|honest_limit=192|alpha_unchanged=NO"),
        hbp.replace("theorems_withdrawn=NONE|conclusions_changed=NONE|frozen_receipts_rewritten="
                    "NONE|mutations_run=10",
                    "theorems_withdrawn=THREE|conclusions_changed=MANY"
                    "|frozen_receipts_rewritten=FIVE|mutations_run=10"),
        hbp.replace("id=YM4-STALE-R117|status=DRAFT_CHECKED",
                    "id=YM4-STALE-R117|status=FINITE_PASS"),
        hbp.replace("id=YM4-BAND-R118|status=DRAFT_CHECKED",
                    "id=YM4-BAND-R118|status=FINITE_PASS"),
        hbp.replace("id=YM4-LEDGER-R121|status=DRAFT_CHECKED",
                    "id=YM4-LEDGER-R121|status=FINITE_PASS"),
        hbp.replace("id=YM4-TAIL-R122|status=DRAFT_CHECKED",
                    "id=YM4-TAIL-R122|status=FINITE_PASS"),
        hbp.replace("id=YM4-ROUTES-R123|status=DRAFT_CHECKED",
                    "id=YM4-ROUTES-R123|status=FINITE_PASS"),
        hbp.replace("id=YM4-WINDOW-R124|status=DRAFT_CHECKED",
                    "id=YM4-WINDOW-R124|status=FINITE_PASS"),
        hbp.replace("id=YM4-CORE-R125|status=DRAFT_CHECKED",
                    "id=YM4-CORE-R125|status=FINITE_PASS"),
        hbp.replace("DOES NOT DISCHARGE THE EXPOSURE",
                    "DISCHARGES THE EXPOSURE"),
        hbp.replace("ASYMPTOTIC FREEDOM IS A STATED PHYSICAL INPUT",
                    "ASYMPTOTIC FREEDOM IS CERTIFIED HERE"),
        hbp.replace("THIS REVIEW DOES NOT CLAIM THE ROUTES CANNOT MEET",
                    "THIS REVIEW PROVES THE ROUTES CANNOT MEET"),
        hbp.replace("THEOREM S DOES NOT NEED THE GRADING ABOVE LEVEL FIVE",
                    "THEOREM S NEEDS THE GRADING ABOVE LEVEL FIVE"),
        hbp.replace("THE FINDINGS FILE IS OUTSIDE BOTH REPOSITORIES",
                    "THE FINDINGS FILE IS IN THIS REPOSITORY"),
        hbp.replace("id=YM4-CHAIN-R119|status=DRAFT_CHECKED",
                    "id=YM4-CHAIN-R119|status=FINITE_PASS"),
        hbp.replace("id=YM4-VOLUME-R120|status=DRAFT_CHECKED",
                    "id=YM4-VOLUME-R120|status=FINITE_PASS"),
        hbp.replace("NO REPLACEMENT FOR THAT TAIL IS SUPPLIED HERE",
                    "A REPLACEMENT FOR THAT TAIL IS SUPPLIED HERE"),
        hbp.replace("THIS DOES NOT SAY THE SPECTRAL GAP FAILS",
                    "THIS SAYS THE SPECTRAL GAP FAILS"),
        hbp.replace("THE WITNESS IS EXHIBITED, NOT DERIVED IN CLOSED FORM",
                    "THE WITNESS IS DERIVED IN CLOSED FORM"),
        hbp.replace("WHAT IS WITHDRAWN IS A STATEMENT ABOUT THE BUDGET AND NOT THE BUDGET",
                    "WHAT IS WITHDRAWN IS THE BUDGET"),
        hbp.replace("dependencies=YM4-CLUSTER-R105,YM4-CHARS-R107,YM4-BAND-R118|",
                    "dependencies=YM4-04|"),
        hbp.replace("CORRECTED BY YM4-VOLUME-R120", "CONFIRMED BY YM4-VOLUME-R120"),
        hbp.replace("corrected=49326278/1000000,6222222/1000000,A_FACTOR_OF_ABOUT_77",
                    "corrected=217841499/1000000,6975999/1000000,A_FACTOR_OF_ABOUT_340"),
        hbp.replace("ceiling_at_every_coupling=64|reported_exceeded_it=YES",
                    "ceiling_at_every_coupling=640|reported_exceeded_it=NO"),
        hbp.replace("the_gain_is_still_real_and_large=YES|what_is_withdrawn="
                    "THE_SIZE_NOT_THE_EXISTENCE",
                    "the_gain_is_still_real_and_large=NO|what_is_withdrawn=THE_WHOLE_GAIN"),
        hbp.replace("id=YM4-BUDGET-R116|status=DRAFT_CHECKED",
                    "id=YM4-BUDGET-R116|status=FINITE_PASS"),
        hbp.replace("pairs=150|first_route_moved=43|second_route_moved=0",
                    "pairs=150|first_route_moved=43|second_route_moved=43"),
        hbp.replace("flattened_sign_caught=58_of_60|before_this_it_was_caught=0_of_ANY",
                    "flattened_sign_caught=0_of_60|before_this_it_was_caught=60_of_ANY"),
        hbp.replace("mutations_run=8|mutations_caught=8|non_discriminating_recorded=NONE",
                    "mutations_run=8|mutations_caught=4|non_discriminating_recorded=FOUR"),
        hbp.replace("id=YM4-BLIND-R115|status=DRAFT_CHECKED",
                    "id=YM4-BLIND-R115|status=FINITE_PASS"),
        hbp.replace("largest_admissible_reference_box_number=7957/1000000"
                    "|registered_threshold=359/10000|the_chain_demands_about=4_TIMES_TIGHTER",
                    "largest_admissible_reference_box_number=359000/1000000"
                    "|registered_threshold=359/10000|the_chain_demands_about=1_TIMES_TIGHTER"),
        hbp.replace("anchored=16/16_POSITIVE|crossing_the_plane=12/16_BROKEN",
                    "anchored=16/16_POSITIVE|crossing_the_plane=0/16_BROKEN"),
        hbp.replace("|the_lemma_is_TRUE=YES|levels_checked=8",
                    "|the_lemma_is_TRUE=NO|levels_checked=8"),
        hbp.replace("id=YM4-REPAIRS-R114|status=DRAFT_CHECKED",
                    "id=YM4-REPAIRS-R114|status=FINITE_PASS"),
        hbp.replace("vacuous=SEVEN_ACROSS_FOUR_REVIEWS|cases=240|firings_on_clean_input=1680",
                    "vacuous=NONE_AT_ALL|cases=240|firings_on_clean_input=0"),
        hbp.replace("withdraws=NO_THEOREM|frozen_receipts_rewritten=NONE",
                    "withdraws=THEOREM_D|frozen_receipts_rewritten=FOUR"),
        hbp.replace("depends_on=YM4-MATRIX-R96"
                    "|does_not_depend_on=YM4-LANDING-R94_WHICH_IS_CONDITIONAL",
                    "depends_on=YM4-LANDING-R94|does_not_depend_on=NOTHING"),
        hbp.replace("id=YM4-CONTROLS-R113|status=DRAFT_CHECKED",
                    "id=YM4-CONTROLS-R113|status=FINITE_PASS"),
        hbp.replace("corrected_suppression=958558/1000000|above_one=NO",
                    "corrected_suppression=1394932/1000000|above_one=YES"),
        hbp.replace("window_reported_was=124|window_is=62",
                    "window_reported_was=124|window_is=124"),
        hbp.replace("lemma_b1=WEAKENED_NOT_CLOSED|A_minus_one_refutation=STANDS",
                    "lemma_b1=CLOSED|A_minus_one_refutation=WITHDRAWN"),
        hbp.replace("id=YM4-CORRECT-R112|status=DRAFT_CHECKED",
                    "id=YM4-CORRECT-R112|status=FINITE_PASS"),
        hbp.replace("shared_link_route=FALSE|least_shared_links=0,1,1,1,1",
                    "shared_link_route=TRUE|least_shared_links=0,1,2,3,4"),
        hbp.replace("measured_growth=ABOUT_25|provable_growth_bound=54"
                    "|the_slack_cannot_be_taken=YES",
                    "measured_growth=ABOUT_25|provable_growth_bound=25"
                    "|the_slack_cannot_be_taken=NO"),
        hbp.replace("|radius=UNCHANGED|window=A_FACTOR_OF_ABOUT_124_IN_THE_COUPLING",
                    "|radius=DOUBLED|window=CLOSED"),
        hbp.replace("id=YM4-SHARP-R111|status=DRAFT_CHECKED",
                    "id=YM4-SHARP-R111|status=FINITE_PASS"),
        hbp.replace("the_threshold_used_was_LOOSER_than_the_registered_one=YES|nothing_fails=YES",
                    "the_threshold_used_was_LOOSER_than_the_registered_one=NO|nothing_fails=NO"),
        hbp.replace("corrected_requirement=3244683/16000000|region_is_absorbing=YES",
                    "corrected_requirement=3436565/16000000|region_is_absorbing=NO"),
        hbp.replace("|hypothesis_proved_here=NO|hypothesis_weakened_here=NO",
                    "|hypothesis_proved_here=YES|hypothesis_weakened_here=YES"),
        hbp.replace("id=YM4-CLOSE-R110|status=DRAFT_CHECKED",
                    "id=YM4-CLOSE-R110|status=FINITE_PASS"),
        hbp.replace("criterion=SUFFICIENT_AND_CRUDE", "criterion=SHARP"),
        hbp.replace("|polymer_machinery=USED_NOT_REPROVED|reaches_the_continuum=NO",
                    "|polymer_machinery=REPROVED|reaches_the_continuum=YES"),
        hbp.replace("animals=1,20,458,11132|fuss_catalan_bounds=1,20,590,20540",
                    "animals=1,20,458,11132|fuss_catalan_bounds=1,20,400,10000"),
        hbp.replace("id=YM4-FOUR-R109|status=DRAFT_CHECKED",
                    "id=YM4-FOUR-R109|status=FINITE_PASS"),
        hbp.replace("four_dimensional_blocking_of_the_wilson_action=NOT_COMPUTED_HERE",
                    "four_dimensional_blocking_of_the_wilson_action=COMPUTED"),
        hbp.replace("discharged_in_a_model_not_for_four_dimensional_yang_mills=YES",
                    "discharged_in_a_model_not_for_four_dimensional_yang_mills=NO"),
        hbp.replace("|requirement=3436565/16000000|meets_the_requirement_at_every_coupling_tested="
                    "YES_AND_ASSERTED",
                    "|requirement=1/1|meets_the_requirement_at_every_coupling_tested=NO"),
        hbp.replace("id=YM4-BLOCK-R108|status=DRAFT_CHECKED",
                    "id=YM4-BLOCK-R108|status=FINITE_PASS"),
        hbp.replace("terms_acting=AT_MOST_FOUR_M_WHATEVER_N_IS",
                    "terms_acting=AT_MOST_N"),
        hbp.replace("beta=COMPUTED_NOT_ASSUMED", "beta=ASSUMED"),
        hbp.replace("|discharges_rather_than_reduces=YES|what_remains=THE_SIZE_OF_ONE_TERM_ON_ONE_"
                    "PLAQUETTE",
                    "|discharges_rather_than_reduces=NO|what_remains=NOTHING"),
        hbp.replace("id=YM4-CHARS-R107|status=DRAFT_CHECKED",
                    "id=YM4-CHARS-R107|status=FINITE_PASS"),
        hbp.replace("engine=A_SCHUR_COMPLEMENT_APPLIED_TWICE",
                    "engine=A_SCHUR_COMPLEMENT_APPLIED_ONCE"),
        hbp.replace("bound_is=QUADRATIC_NOT_LINEAR", "bound_is=LINEAR"),
        hbp.replace("|eigenvalues_computed=NONE|minors_checked_against_permutation_expansion=378",
                    "|eigenvalues_computed=ALL|minors_checked_against_permutation_expansion=0"),
        hbp.replace("id=YM4-LEVELS-R106|status=DRAFT_CHECKED",
                    "id=YM4-LEVELS-R106|status=FINITE_PASS"),
        hbp.replace("triangle_is_tight_for_the_spread=YES",
                    "triangle_is_tight_for_the_spread=NO"),
        hbp.replace("cap_on_the_total_across_the_slice=NONE",
                    "cap_on_the_total_across_the_slice=192"),
        hbp.replace("|proved_here=NO|weaker_than_the_old_open_input=YES|closes_the_open_problem=NO",
                    "|proved_here=YES|weaker_than_the_old_open_input=YES|closes_the_open_problem=YES"),
        hbp.replace("id=YM4-CLUSTER-R105|status=DRAFT_CHECKED",
                    "id=YM4-CLUSTER-R105|status=FINITE_PASS"),
        hbp.replace("corrects=COROLLARY_H2_OF_YM4-BOUND-R101",
                    "corrects=NOTHING"),
        hbp.replace("hypothesis_now=TWO_SIDED_EIGENVALUE_COMPARISON",
                    "hypothesis_now=THE_ORDER_OF_QUADRATIC_FORMS"),
        hbp.replace("conclusions_of_YM4-BOUND-R101_YM4-TIGHT-R102_YM4-SHARP-R103=UNCHANGED",
                    "conclusions_of_YM4-BOUND-R101_YM4-TIGHT-R102_YM4-SHARP-R103=WITHDRAWN"),
        hbp.replace("id=YM4-WEAKER-R104|status=DRAFT_CHECKED",
                    "id=YM4-WEAKER-R104|status=FINITE_PASS"),
        hbp.replace("still_standing=THE_TIME_LOCAL_TRANSFER_REPRESENTATION",
                    "still_standing=NOTHING"),
        hbp.replace("does_not_supersede=YM4-BOUND-R101_THEOREM_H",
                    "supersedes=YM4-BOUND-R101_THEOREM_H"),
        hbp.replace("still_open=A_BOUND_ON_THE_OPERATOR_NORM_OF_THE_UNEXPLAINED_PART_OF_THE_BLOCKED_ACTION",
                    "still_open=NOTHING"),
        hbp.replace("landing_reading_of_YM4-LANDING-COST-R97=STAYS_WITHDRAWN",
                    "landing_reading_of_YM4-LANDING-COST-R97=RESTORED"),
        hbp.replace("withdrawn=THE_LANDING_READING",
                    "withdrawn=NOTHING"),
        hbp.replace("M5_odd_first_exponent=NOT_COVERED",
                    "M5_odd_first_exponent=COVERED"),
        hbp.replace("measurement=FLOATING_POINT_OUTSIDE_THE_CERTIFICATE_PATH",
                    "measurement=CERTIFIED"),
        hbp.replace("checked_on_instances_only=POWER_SUMS,HOLDER,TRACE_CONVEXITY",
                    "checked_on_instances_only=NONE"),
        hbp.replace("id=YM4-CERT-R95|status=DRAFT_CHECKED",
                    "id=YM4-CERT-R95|status=FINITE_PASS"),
        hbp.replace("REVIEW95_CERT|date=2026-12-24|class=CERTIFICATES",
                    "REVIEW95_CERT|date=2026-12-24|class=PROVED"),
        hbp.replace("id=YM4-LANDING-R94|status=CONDITIONAL",
                    "id=YM4-LANDING-R94|status=FINITE_PASS"),
        hbp.replace("dependencies=YM4-29,YM4-28,YM4-Q07|",
                    "dependencies=YM4-29,YM4-28,YM4-Q07,YM4-LANDING-R94|"),
        hbp.replace("REVIEW94_LANDING|date=2026-12-24|class=CONDITIONAL",
                    "REVIEW94_LANDING|date=2026-12-24|class=PROVED"),
        hbp.replace("id=YM4-BOX-R132|status=DRAFT_CHECKED",
                    "id=YM4-BOX-R132|status=FINITE_PASS"),
        hbp.replace("dependencies=YM4-BOX-R82,YM4-BOX-R85,YM4-BOX-R93|",
                    "dependencies=NONE|"),
        hbp.replace("REVIEW132_BOX|date=2026-12-29|class=PROOF_CANDIDATE",
                    "REVIEW132_BOX|date=2026-12-29|class=PROVED"),
        hbp.replace("|record_claimed=NO|", "|record_claimed=YES|"),
        hbp.replace("range=0<beta<=93/100", "range=0<beta<=1"),
        hbp.replace("|errors_found_by=SECOND_READER|", "|errors_found_by=NOBODY|"),
        hbp.replace("|owner_read=RECORDED_2026-12-29_REPAIRED_VERSION|external_review=NONE|",
                    "|owner_read=RECORDED_2026-12-29_REPAIRED_VERSION|external_review=PASSED|"),
        hbp.replace("|spacing=FIXED|outside_review=NONE|", "|spacing=FIXED|outside_review=PASSED|"),
        hbp.replace("which found one false sentence in the proof of Lemma A", "which found nothing"),
        hbp.replace("|from=17/50|to=93/100|", "|from=17/50|to=1|"),
        hbp.replace("|outcome=GOOD|counts_as_external_review=NO|",
                    "|outcome=GOOD|counts_as_external_review=YES|"),
        hbp.replace("id=YM4-BOX-R136|status=DRAFT_CHECKED",
                    "id=YM4-BOX-R136|status=FINITE_PASS"),
        hbp.replace("dependencies=YM4-BOX-R82,YM4-BOX-R93,YM4-BOX-R132|",
                    "dependencies=NONE|"),
        hbp.replace("REVIEW136_BOX|date=2026-12-30|class=PROOF_CANDIDATE",
                    "REVIEW136_BOX|date=2026-12-30|class=PROVED"),
        hbp.replace("|checked_range_unchanged=0<beta<=93/100|",
                    "|checked_range_unchanged=0<beta<=95/100|"),
        hbp.replace("|range=93/100<=beta<=95/100|", "|range=93/100<=beta<=1|"),
        hbp.replace("id=YM4-SMALL-FIELDS-R137|status=DRAFT_CHECKED",
                    "id=YM4-SMALL-FIELDS-R137|status=FINITE_PASS"),
        hbp.replace("|radius_on_every_link=1/1100|", "|radius_on_every_link=1/36|"),
        hbp.replace("which found one error, a missing factor in the density", "which found no error"),
        hbp.replace("|large_fields=NOT_TREATED|", "|large_fields=CONTROLLED|"),
        hbp.replace("|repaired_text_read_again=NO|", "|repaired_text_read_again=YES|"),
        hbp.replace("id=YM4-LARGER-RADIUS-R139|status=DRAFT_CHECKED",
                    "id=YM4-LARGER-RADIUS-R139|status=FINITE_PASS"),
        hbp.replace("|radius_1/315_background_angle_le=1/150|", "|radius_1/315_background_angle_le=1/48|"),
        hbp.replace("the packaged programs and the final text were not read again", "all of it was read"),
        hbp.replace("dependencies=YM4-SMALL-FIELDS-R137,YM4-THIRTY-SIXTH-R134,YM4-THIRTY-THIRD-R135,YM4-FORTIETH-R131|",
                    "dependencies=YM4-04|"),
        hbp.replace("id=YM4-ALL-DISTANCES-R147|status=DRAFT_CHECKED",
                    "id=YM4-ALL-DISTANCES-R147|status=FINITE_PASS"),
        hbp.replace("|beta_ge=9^23|coarse_angle_le=4e-11|", "|beta_ge=9^23|coarse_angle_le=1/30|"),
        hbp.replace("|steps=ONE|mass_gap=NOT_SHOWN|", "|steps=ONE|mass_gap=SHOWN|"),
        hbp.replace("|form_of_the_blocked_action_for_a_next_step=NOT_SHOWN|", "|form_of_the_blocked_action_for_a_next_step=SHOWN|"),
        hbp.replace("the first proof of Corollary L was wrong", "the first proof of Corollary L was right"),
        hbp.replace("with an angle <= 4e-11, everywhere. ", "with an angle <= 4e-11, somewhere. "),
        hbp.replace("id=YM4-FULL-DECAY-R146|status=DRAFT_CHECKED",
                    "id=YM4-FULL-DECAY-R146|status=FINITE_PASS"),
        hbp.replace("|beta_ge=9^22|coarse_angle_le=1e-10|", "|beta_ge=6|coarse_angle_le=1e-10|"),
        hbp.replace("|decay_to_zero=NOT_SHOWN|locality_of_the_blocked_action=NOT_SHOWN|", "|decay_to_zero=SHOWN|locality_of_the_blocked_action=NOT_SHOWN|"),
        hbp.replace("|decay_to_zero=NOT_SHOWN|locality_of_the_blocked_action=NOT_SHOWN|", "|decay_to_zero=NOT_SHOWN|locality_of_the_blocked_action=SHOWN|"),
        hbp.replace("not the mass gap; no locality of the blocked action; ", "the mass gap; "),
        hbp.replace("and does not go to zero: it stops at about exp(-10^10)", "and goes to zero"),
        hbp.replace("id=YM4-BACKGROUND-R145|status=DRAFT_CHECKED",
                    "id=YM4-BACKGROUND-R145|status=FINITE_PASS"),
        hbp.replace("|coarse_angle_le=1/2500|background=EXISTS|", "|coarse_angle_le=1/30|background=EXISTS|"),
        hbp.replace("|fine_angle_le=1/680|factor_le=3.66|", "|fine_angle_le=1/680|factor_le=3.64|"),
        hbp.replace("|decay_of_the_full_measure=NOT_SHOWN|steps=ONE|", "|decay_of_the_full_measure=SHOWN|steps=ONE|"),
        hbp.replace("its bound is not uniform in the volume; ", "its bound is uniform in the volume; "),
        hbp.replace("Coarse fields with a larger square are not treated. ", ""),
        hbp.replace("id=YM4-FULL-MEASURE-R144|status=DRAFT_CHECKED",
                    "id=YM4-FULL-MEASURE-R144|status=FINITE_PASS"),
        hbp.replace("|beta_ge=9^19|coarse_angle_le=3e-9|", "|beta_ge=9^9|coarse_angle_le=3e-9|"),
        hbp.replace("|averages=UP_TO_ETA|", "|averages=EXACT|"),
        hbp.replace("|decay=NOT_SHOWN|connection_with_the_cut_off_measures=NONE|", "|decay=SHOWN|connection_with_the_cut_off_measures=NONE|"),
        hbp.replace("no decay of correlations; not the mass gap; ", "the mass gap; "),
        hbp.replace("every square of the coarse field with an angle <= 3e-9", "any coarse field"),
        hbp.replace("id=YM4-NEARLY-FLAT-R143|status=DRAFT_CHECKED",
                    "id=YM4-NEARLY-FLAT-R143|status=FINITE_PASS"),
        hbp.replace("|background_angle_le=1/20000|field_angle_le_1/1300=", "|background_angle_le=1/1300|field_angle_le_1/1300="),
        hbp.replace("|weight_of_the_fields_outside=NOT_BOUNDED|", "|weight_of_the_fields_outside=BOUNDED|"),
        hbp.replace("nearly flat fields whose averages belong to no such background are not treated; ", ""),
        hbp.replace("around a background with angles <= 1/20000 whose existence is assumed", "around a background with angles <= 1/20000"),
        hbp.replace("The weight of the fields outside the set of YM4-LINKS-AND-SQUARES-R140 is not bounded; ", ""),
        hbp.replace("id=YM4-ALL-LINKS-R142|status=DRAFT_CHECKED",
                    "id=YM4-ALL-LINKS-R142|status=FINITE_PASS"),
        hbp.replace("id=YM4-DECAY-R142|status=DRAFT_CHECKED",
                    "id=YM4-DECAY-R142|status=FINITE_PASS"),
        hbp.replace("|one_link_beyond_4/5_le=11e-7|", "|one_link_beyond_4/5_le=11e-8|"),
        hbp.replace("|decay_length_in_blocks=100|", "|decay_length_in_blocks=1|"),
        hbp.replace("|decay_on_the_set_of_Review_140=NOT_SHOWN|", "|decay_on_the_set_of_Review_140=SHOWN|"),
        hbp.replace("|such_a_set_holds_almost_everything=beta_ge_9^10|", "|such_a_set_holds_almost_everything=beta_ge_9^7|"),
        hbp.replace("decay is not shown on the set of YM4-LINKS-AND-SQUARES-R140 itself; ", ""),
        hbp.replace("; not the mass gap; ", "; the mass gap; "),
        hbp.replace("id=YM4-AVERAGE-FIELD-R141|status=DRAFT_CHECKED",
                    "id=YM4-AVERAGE-FIELD-R141|status=FINITE_PASS"),
        hbp.replace("|one_link_or_square_at_a_time=YES|", "|one_link_or_square_at_a_time=NO|"),
        hbp.replace("with angles <= 1/3000 whose existence is assumed", "with angles <= 1/3000"),
        hbp.replace("|average_of_a_link_le=1/15_OF_1/173|", "|average_of_a_link_le=1/150_OF_1/173|"),
        hbp.replace("|background_angle_le=1/3000|", "|background_angle_le=1/360|"),
        hbp.replace("id=YM4-LINKS-AND-SQUARES-R140|status=DRAFT_CHECKED",
                    "id=YM4-LINKS-AND-SQUARES-R140|status=FINITE_PASS"),
        hbp.replace("|measure=CUT_OFF_AT_THE_SET|", "|measure=FULL|"),
        hbp.replace("|mean=NOT_BOUNDED|", "|mean=BOUNDED|"),
        hbp.replace("with angles <= 1/360 whose existence is assumed", "with angles <= 1/360"),
        hbp.replace("|beta_at_least=9^7|", "|beta_at_least=9^6|"),
        hbp.replace("|earlier_results_that_fall=NONE|large_fields=NOT_TREATED|target_coupling_9^7=NOT_REACHED|",
                    "|earlier_results_that_fall=NONE|large_fields=NOT_TREATED|target_coupling_9^7=REACHED|"),
        hbp.replace("id=YM4-ANGLE-R130|status=DRAFT_CHECKED",
                    "id=YM4-ANGLE-R130|status=FINITE_PASS"),
        hbp.replace("|floor_2/5_to_angle=1/90|", "|floor_2/5_to_angle=1/30|"),
        hbp.replace("id=YM4-FORTIETH-R131|status=DRAFT_CHECKED",
                    "id=YM4-FORTIETH-R131|status=FINITE_PASS"),
        hbp.replace("|floor_1/10_to_angle=1/40|", "|floor_1/10_to_angle=1/30|"),
        hbp.replace("|error_found_by=SECOND_READER|", "|error_found_by=NOBODY|"),
        hbp.replace("id=YM4-THIRTY-FOURTH-R133|status=DRAFT_CHECKED",
                    "id=YM4-THIRTY-FOURTH-R133|status=FINITE_PASS"),
        hbp.replace("id=YM4-THIRTY-SIXTH-R134|status=DRAFT_CHECKED",
                    "id=YM4-THIRTY-SIXTH-R134|status=FINITE_PASS"),
        hbp.replace("id=YM4-THIRTY-THIRD-R135|status=DRAFT_CHECKED",
                    "id=YM4-THIRTY-THIRD-R135|status=FINITE_PASS"),
        hbp.replace("|floor_1/10_to_angle=1/36|", "|floor_1/10_to_angle=1/33|"),
        hbp.replace("|floor_1/100_to_angle=1/33|", "|floor_1/100_to_angle=1/30|"),
        hbp.replace("|working_milestone_of_the_owner=1/36_FLOOR_1/10|target_angle=1/30|YM4_27S=OPEN|",
                    "|working_milestone_of_the_owner=1/36_FLOOR_1/10|target_angle=1/36|YM4_27S=CLOSED|"),
        hbp.replace("which found no false estimate", "which proved it"),
        hbp.replace("|second_reader=AI_AGENT_OF_THE_SAME_KIND|",
                    "|second_reader=EXTERNAL_MATHEMATICIAN|"),
        hbp.replace("dependencies=YM4-29,YM4-28,YM4-Q07|",
                    "dependencies=YM4-29,YM4-28,YM4-Q07,YM4-BOX-R132|"),
        hbp.replace("id=YM4-BOX-R93|status=DRAFT_CHECKED",
                    "id=YM4-BOX-R93|status=FINITE_PASS"),
        hbp.replace("dependencies=YM4-BOX-R82,YM4-BOX-R85,YM4-BOX-R88,YM4-BOX-R90,YM4-BOX-R91|",
                    "dependencies=YM4-04|"),
        hbp.replace("REVIEW93_BOX|date=2026-12-24|class=PROOF_CANDIDATE",
                    "REVIEW93_BOX|date=2026-12-24|class=PROVED"),
        hbp.replace("owner_read=REPORTED_20261224|external_review=NONE",
                    "owner_read=REPORTED_20261224|external_review=PASSED"),
        hbp.replace("counts_as_external_review=NO",
                    "counts_as_external_review=YES"),
        hbp.replace("name=NOT_GIVEN|written_comments=NONE",
                    "name=NOT_GIVEN|written_comments=RECEIVED"),
    ):
        try:
            hbp_nodes(bad)
        except ValueError:
            failures += 1
    for bad in (page + "<script></script>", page + " onload=bad"):
        try:
            verify_no_runtime_code(bad)
        except ValueError:
            failures += 1
    try:
        well_formed_markup(overview.replace(
            "</svg>", "<title>ratio <=9/500</title></svg>"))
    except ValueError:
        failures += 1
    require(failures == 267, "negative_scope_controls_not_enforced")
    print("ATLAS4D_INDEX|nodes=234|subgates=11|critical_open=3"
          "|optional_open=6|external_import=1|retired=1|external_leads=25"
          "|crossrepo=3|json=0")
    print("ATLAS4D_VIEW|graph_modes=4|camera_positions=3"
          "|script_free=YES|source_cards=234|json=0")
    print("ATLAS4D_ADVERSARIES|negative_controls=267_REJECTED"
          "|physics_from_plot=NONE|json=0")


def main():
    external_one_cube_exact_rational()
    exact_jacobian_su2_fixture()
    atlas_provenance()
    print("ATLAS4D_VERDICT|source_ledger=PASS|external_exact_constants=PASS"
          "|3D_graph=PASS|open_dependencies=VISIBLE"
          "|continuous_SU2_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
