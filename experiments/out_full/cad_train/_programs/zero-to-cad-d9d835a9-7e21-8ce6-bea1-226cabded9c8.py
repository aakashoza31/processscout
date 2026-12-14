import sand3d as s3d

PULLEY_OUTER_DIAMETER = 80.0
PULLEY_WIDTH = 20.0
THROUGH_HOLE_DIAMETER = 15.0
RIB_HEIGHT = 2.0
RIB_DEPTH = 1.5
RIB_COUNT = 20
CHAMFER_DISTANCE = 0.5
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 2.0
KEYWAY_WIDTH = 4.0
KEYWAY_DEPTH = 6.0
KEYWAY_OFFSET_RADIUS = THROUGH_HOLE_DIAMETER / 2 + 5.0

pulley = s3d.cylinder("Pulley", PULLEY_OUTER_DIAMETER, PULLEY_WIDTH)
s3d.hole(pulley, THROUGH_HOLE_DIAMETER)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=PULLEY_WIDTH)
s3d.join(pulley, boss)
s3d.chamfer(pulley, CHAMFER_DISTANCE, angle=30)
keyway = s3d.at(s3d.box("keyway cutter", KEYWAY_DEPTH, KEYWAY_WIDTH, PULLEY_WIDTH + 2), x=KEYWAY_OFFSET_RADIUS)
s3d.cut(pulley, keyway)
rib_tool = s3d.box("rib cutter", RIB_DEPTH, RIB_HEIGHT, PULLEY_WIDTH)
rib_tools = s3d.at(rib_tool, on=s3d.ring(RIB_COUNT, PULLEY_OUTER_DIAMETER / 2 - RIB_DEPTH / 2))
s3d.cut(pulley, rib_tools)