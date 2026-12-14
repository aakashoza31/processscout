import sand3d as s3d
import math

OUTER_HEX_RADIUS = 25
FRAME_THICKNESS = 5
THICKNESS = 10
LATTICE_HEX_RADIUS = 4
LATTICE_SPACING = 18
HOLE_DIAMETER = 5
HOLE_SPACING = 35
CHAMFER_SIZE = 1
BOSS_RADIUS = 2

base = s3d.extrude("Base", s3d.polygon(6, OUTER_HEX_RADIUS), THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="side", angle=45)
inner_radius = OUTER_HEX_RADIUS - FRAME_THICKNESS
max_range = inner_radius * math.cos(math.radians(30))
point = LATTICE_SPACING - max_range
cutter = s3d.at(s3d.extrude("Lattice cutter", s3d.polygon(6, LATTICE_HEX_RADIUS), THICKNESS + 2 * CHAMFER_SIZE), x=point, y=point, z=-CHAMFER_SIZE)
s3d.cut(base, cutter)
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, THICKNESS)
s3d.join(base, boss)