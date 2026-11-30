# Review 27 source inventory

Research review by Claude (AI), 30 November 2026, following review 26. It tests the robustness of the H0-whitened gluing bound for the relative floor on the M = 4 torus.
- At the tiled worst field, whitened 2⁴-box floors at 9 of 16 offsets lie in [0.8173, 0.8193].
- A non-periodic admissible hard field (θ_max = 0.0333308) has floor 0.8080, patch floors of 0.845–0.850 that order by weak-mode energy, and an L = 2 gluing term of about −0.122. Its glued bound is about 0.678.
- At both fields the gluing loss is about 0.64 × the floor drop.

The floating-point scripts and the result file are kept in the project and conversation attachments, outside this proof tree. No gate exception.

| Original attachment | SHA-256 |
|---|---|
| 27-GLUING-ROBUSTNESS-2026-11-30.md | 70ffdac68a732b0698f9ffaec42cb1f79eaaedd97503e0773f0e53e9ca6a2d4a |
| 27-np_field.py | dbbf859136a9af45bd47ffb332c5aafe8652fbf69340ee952b9d5a3eb295603e |
| 27-iface.py | fb63384386a01af858d20946ad61024247969e8c45a470b3c91d6a2e527ddb81 |
| 27-iface_floor.py | 1d3ef2880e60f2162a43725d56d4317e63ce4b926463746f9a961f38891b7d84 |
| 27-iface_white.py | 97473b4773d4fd7fb0c16ae5deb6ed7664f8b6d3758632e17e6b3d9c2778982b |
| 27-results.json | ec20da51e9a46d4672c35dfb6180fdf023f496db614b82b2fdf29cfaa500abdb |

The scripts use the review 10/12/14/25 modules with YM_MC=4. Floating-point results are exploratory, not certificates. Only the review text and this inventory are committed.
