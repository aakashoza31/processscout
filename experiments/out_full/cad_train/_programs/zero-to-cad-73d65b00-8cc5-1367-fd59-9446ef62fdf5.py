import sand3d as s3d
import math

OUTER_FLAT = 80.0
THICKNESS = 10.0
GROOVE_WIDTH = 3.0
GROOVE_DEPTH = 2.5
CHAMFER = 1.0
BOSS_DIA = 20.0
BOSS_HEIGHT = 5.0
MOUNT_HOLE_DIA = 5.0
HOLE_DIA = 4.0
HOLE_DEPTH = 6.0
PATTERN_SPACING = 12.0
PATTERN_ROWS = 4
PATTERN_COLS = 5
RIB_WIDTH = 6.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0

base = s3d.extrude("Base", s3d.polygon(6, OUTER_FLAT), THICKNESS)
s3d.chamfer(base, CHAMFER, edges="side")
s3d.pocket(base, s3d.polygon(6, OUTER_FLAT - 2 * GROOVE_WIDTH), depth=GROOVE_DEPTH, on=base.face("top"))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_HEIGHT), z=THICKNESS - BOSS_HEIGHT)
s3d.join(base, boss)
s3d.hole(base, MOUNT_HOLE_DIA, depth=THICKNESS + 2 * THICKNESS, on=(0, 0))
s3d.hole(base, HOLE_DIA, depth=HOLE_DEPTH + THICKNESS / 2, on=s3d.grid(PATTERN_COLS, PATTERN_ROWS, PATTERN_SPACING, PATTERN_SPACING * math.sqrt(3) / 2, stagger=True))
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS), RIB_HEIGHT)
ribs = s3d.at(rib, x=OUTER_FLAT / 2 - RIB_WIDTH / 2, on=s3d.ring(3, 0, angle=120))
s3d.join(base, ribs)