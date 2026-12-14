import sand3d as s3d
OUTER_WIDTH = 80.0
OUTER_HEIGHT = 60.0
COVER_THICKNESS = 10.0
WALL_THICKNESS = 2.0
RIB_HEIGHT = 2.0
RIB_OFFSET = 5.0
LIP_CHAMFER = 0.5
HOLE_DIAMETER = 6.0
HOLE_OFFSET_X = 0.0
HOLE_OFFSET_Y = 0.0
BOLT_HEAD_DIAMETER = 10.0
BOLT_HEAD_HEIGHT = 2.0
base = s3d.box("Cover", OUTER_WIDTH, OUTER_HEIGHT, COVER_THICKNESS)
cavity = s3d.box("Cavity cutter", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS, COVER_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(base, cavity)
rim = s3d.box("Rim", OUTER_WIDTH, OUTER_HEIGHT, RIB_HEIGHT)
inner = s3d.box("Rim cutter", OUTER_WIDTH - 2 * RIB_OFFSET, OUTER_HEIGHT - 2 * RIB_OFFSET, RIB_HEIGHT + WALL_THICKNESS)
inner = s3d.at(inner, z=COVER_THICKNESS)
rim = s3d.at(rim, z=COVER_THICKNESS)
s3d.cut(rim, inner)
s3d.join(base, rim)
s3d.hole(base, HOLE_DIAMETER, on=(HOLE_OFFSET_X, HOLE_OFFSET_Y), depth=COVER_THICKNESS + RIB_HEIGHT)
boss = s3d.cylinder("Boss", BOLT_HEAD_DIAMETER, BOLT_HEAD_HEIGHT)
boss = s3d.at(boss, x=HOLE_OFFSET_X, y=HOLE_OFFSET_Y)
s3d.join(base, boss)
s3d.chamfer(base, LIP_CHAMFER, edges="top")