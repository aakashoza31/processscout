import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 20.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 10.0
HOLE_DIAMETER = 8.0
HOLE_PATTERN_RADIUS = 30.0
HOLE_COUNT = 6
TOP_CHAMFER = 2.0
RECESS_DEPTH = 5.0
RECESS_WIDTH = 30.0
RECESS_HEIGHT = 20.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 5.0

rib_length = BLOCK_WIDTH - 2 * RIB_THICKNESS
rib_x_offset = BLOCK_LENGTH / 2 - RIB_THICKNESS / 2
base = s3d.at(s3d.box("parametric_part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT), z=RIB_HEIGHT)
boss_lower = s3d.at(s3d.cylinder("boss_lower", BOSS_DIAMETER, BOSS_HEIGHT - TOP_CHAMFER), z=RIB_HEIGHT + BLOCK_HEIGHT)
boss_top = s3d.at(s3d.cone("boss_chamfer", BOSS_DIAMETER, TOP_CHAMFER, d2=BOSS_DIAMETER - 2 * TOP_CHAMFER), z=RIB_HEIGHT + BLOCK_HEIGHT + BOSS_HEIGHT - TOP_CHAMFER)
s3d.join(base, boss_lower, boss_top)
s3d.hole(base, HOLE_DIAMETER, depth=BLOCK_HEIGHT + BOSS_HEIGHT + RIB_HEIGHT, on=s3d.ring(HOLE_COUNT, HOLE_PATTERN_RADIUS).move(z=RIB_HEIGHT))
recess_tool = s3d.at(s3d.box("recess", RECESS_WIDTH, RECESS_HEIGHT, RECESS_DEPTH), z=RIB_HEIGHT + BLOCK_HEIGHT + BOSS_HEIGHT - RECESS_DEPTH)
s3d.cut(base, recess_tool)
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, rib_length, RIB_HEIGHT), x=rib_x_offset)
rib_other = s3d.at(s3d.copy(rib), x=-rib_x_offset)
s3d.join(base, rib, rib_other)
