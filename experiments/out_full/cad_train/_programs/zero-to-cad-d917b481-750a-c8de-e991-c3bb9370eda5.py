import sand3d as s3d

OUTER_RADIUS = 40.0
KNOB_HEIGHT = 30.0
WALL_THICKNESS = 4.0
BOSS_DIAMETER = (OUTER_RADIUS - WALL_THICKNESS / 2) * 2
BOSS_HEIGHT = 12.0
MOUNTING_HOLE_DIA = 4.0
MOUNTING_HOLE_OFFSET = 10.0
RIB_COUNT = 12
RIB_THICKNESS = 2.0
RIB_WIDTH = 6.0
RIB_CUT_DEPTH = 6.0
CHAMFER_SIZE = 1.0

knob = s3d.tube("outer shell", OUTER_RADIUS * 2, (OUTER_RADIUS - WALL_THICKNESS) * 2, KNOB_HEIGHT)
boss = s3d.cylinder("central boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(knob, boss)
s3d.hole(knob, MOUNTING_HOLE_DIA, on=s3d.grid(2, 2, MOUNTING_HOLE_OFFSET * 2, MOUNTING_HOLE_OFFSET * 2), depth=BOSS_HEIGHT)
rib_tool = s3d.at(s3d.box("rib cutter", RIB_THICKNESS, RIB_WIDTH, RIB_CUT_DEPTH), x=OUTER_RADIUS, z=KNOB_HEIGHT / 2 - RIB_CUT_DEPTH / 2)
s3d.cut(knob, s3d.at(rib_tool, on=s3d.ring(RIB_COUNT, 0)))
s3d.chamfer(knob, CHAMFER_SIZE, edges="top bottom")