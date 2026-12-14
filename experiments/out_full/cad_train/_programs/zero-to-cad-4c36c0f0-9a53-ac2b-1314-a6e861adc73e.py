import sand3d as s3d
import math
OUTER_DIAMETER = 70.0
WALL_THICKNESS = 2.0
COVER_THICKNESS = 5.0
CHAMFER_SIZE = 0.8
LATCH_WIDTH = 8.0
LATCH_THICKNESS = 2.0
LATCH_TAB_LENGTH = 12.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 1.5
base = s3d.extrude("Cover", s3d.polygon(8, OUTER_DIAMETER), COVER_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")
inner_diameter = OUTER_DIAMETER - 2 * WALL_THICKNESS / math.cos(math.pi / 8)
cavity = s3d.at(s3d.extrude("Cavity", s3d.polygon(8, inner_diameter), COVER_THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(base, cavity)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=COVER_THICKNESS - RIB_HEIGHT)
s3d.join(base, rib)
latch_x = OUTER_DIAMETER / 2 - WALL_THICKNESS / 2
latch = s3d.at(s3d.box("Latch", LATCH_WIDTH, LATCH_THICKNESS, LATCH_TAB_LENGTH), x=latch_x)
s3d.join(base, latch)
slot = s3d.at(s3d.box("LatchSlot", LATCH_WIDTH * 0.6, LATCH_THICKNESS * 0.5, LATCH_TAB_LENGTH + WALL_THICKNESS * 2), x=latch_x, y=LATCH_THICKNESS/2, z=-WALL_THICKNESS*1.5)
s3d.cut(base, slot)