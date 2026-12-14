import sand3d as s3d
import math
OUTER_DIA = 80.0
INNER_DIA = 40.0
HEIGHT = 15.0
TAPER_H = 10.0
TAPER_DEG = 6.0
CHAMFER = 2.0
BOLT_DIA = 5.0
SLOT_W = 6.0
SLOT_L = 12.0
SLOT_D = 4.0

inner_bot_r = INNER_DIA / 2 - TAPER_H * math.tan(math.radians(TAPER_DEG))
hole_radius = (OUTER_DIA / 2 + inner_bot_r) / 2
ring = s3d.revolve("Ring", [(0, 0), (OUTER_DIA / 2, 0), (OUTER_DIA / 2, HEIGHT), (INNER_DIA / 2, HEIGHT), (inner_bot_r, TAPER_H), (inner_bot_r, 0)])
slot = s3d.at(s3d.box("Slot cutter", SLOT_D + 1, SLOT_L, SLOT_W), x=OUTER_DIA / 2 - SLOT_D / 2, z=HEIGHT / 2)
s3d.cut(ring, slot)
hole_tool = s3d.at(s3d.cylinder("Bolt hole cutter", BOLT_DIA, OUTER_DIA + 4), x=hole_radius, z=HEIGHT / 2, rx=90)
s3d.cut(ring, hole_tool)