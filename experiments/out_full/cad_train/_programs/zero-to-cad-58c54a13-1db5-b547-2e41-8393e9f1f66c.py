import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
BOSS_DIAMETER = 50.0
BASE_THICKNESS = 6.0
BOSS_HEIGHT = 4.0
HOLE_DIAMETER = 4.0
HOLE_CLEARANCE = 5.0
HOLE_RADIUS_FROM_CENTER = 20.0
NOTCH_WIDTH = 8.0
NOTCH_DEPTH = 2.0
POCKET_WIDTH = 6.0
POCKET_DEPTH = 2.0
CHAMFER_SIZE = 0.8
POCKET_OFFSET = 15.0
CUTTER_EXTRA_DEPTH = CHAMFER_SIZE * 2
RADIAL_SEGMENTS = 128

base = s3d.tube("Washer base", OUTER_DIAMETER, INNER_DIAMETER, BASE_THICKNESS)
boss = s3d.at(s3d.cylinder("Raised boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, HOLE_CLEARANCE, depth=BASE_THICKNESS + BOSS_HEIGHT + CUTTER_EXTRA_DEPTH, on=s3d.ring(3, HOLE_RADIUS_FROM_CENTER))
pocket_tool = s3d.box("Pocket cutter", POCKET_WIDTH, POCKET_DEPTH, POCKET_DEPTH + CUTTER_EXTRA_DEPTH)
pocket_tool = s3d.at(pocket_tool, z=BASE_THICKNESS + BOSS_HEIGHT - POCKET_DEPTH / 2 - (POCKET_DEPTH + CUTTER_EXTRA_DEPTH) / 2)
tools = [s3d.at(s3d.copy(pocket_tool), x=POCKET_OFFSET), s3d.at(s3d.copy(pocket_tool), x=-POCKET_OFFSET), s3d.at(s3d.copy(pocket_tool), y=POCKET_OFFSET), s3d.at(s3d.copy(pocket_tool), y=-POCKET_OFFSET)]
s3d.delete(pocket_tool)
s3d.cut(base, tools)
s3d.chamfer(base, CHAMFER_SIZE, angle=1)