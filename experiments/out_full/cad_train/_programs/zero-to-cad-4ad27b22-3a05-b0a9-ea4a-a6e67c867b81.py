import sand3d as s3d
import math
LEAF_LENGTH = 70.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 5.0
KNURL_LENGTH = 40.0
KNURL_WIDTH = 10.0
KNURL_DEPTH = 0.5
KNURL_SPACING = 12.0
BOSS_RADIUS = 6.0
BOSS_HEIGHT = 4.0
COUNTERSINK_HOLE_DIA = 4.0
COUNTERSINK_ANGLE = 90.0
HOLE_SPACING = 30.0
EDGE_CHAMFER = 0.5
base = s3d.box("Leaf", LEAF_LENGTH, LEAF_WIDTH, LEAF_THICKNESS)
s3d.chamfer(base, EDGE_CHAMFER, edges="side")
knurl_nx = int(KNURL_LENGTH / KNURL_SPACING) + 1
knurl_ny = int(KNURL_WIDTH / KNURL_SPACING) + 1
knurl_extrusion = KNURL_DEPTH + 0.05
bump = s3d.cylinder("Knurl", KNURL_WIDTH, knurl_extrusion)
bump = s3d.at(bump, on=s3d.grid(knurl_nx, knurl_ny, KNURL_SPACING), z=LEAF_THICKNESS - 0.05)
s3d.join(base, bump)
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT + 0.05)
boss = s3d.at(boss, z=LEAF_THICKNESS + KNURL_DEPTH - 0.05)
s3d.join(base, boss)
s3d.hole(base, COUNTERSINK_HOLE_DIA, on=s3d.grid(2, 1, HOLE_SPACING).move(z=0), csk=(LEAF_THICKNESS, COUNTERSINK_ANGLE))