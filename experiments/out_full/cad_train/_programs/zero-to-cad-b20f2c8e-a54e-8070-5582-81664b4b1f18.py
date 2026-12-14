import sand3d as s3d

OUTER_RADIUS = 30
INNER_RADIUS = 10
BLOCK_LENGTH = 30
TOP_THICKNESS = 5
SLOT_WIDTH = 8
SLOT_DEPTH = 6
CLEARANCE_HOLE_DIAMETER = 5.5
HOLE_PATTERN_RADIUS = (INNER_RADIUS + OUTER_RADIUS) / 2
CHAMFER_DISTANCE = 1
BOSS_RADIUS = 5
BOSS_CENTER_X = INNER_RADIUS - 2

plate = s3d.at(s3d.cylinder("Bearing block", 2 * OUTER_RADIUS, TOP_THICKNESS), z=BLOCK_LENGTH - TOP_THICKNESS)
s3d.hole(plate, 2 * INNER_RADIUS)
slot = s3d.at(s3d.box("Relief slot cutter", SLOT_DEPTH, SLOT_WIDTH, BLOCK_LENGTH + 2), x=OUTER_RADIUS - SLOT_DEPTH / 2, z=BLOCK_LENGTH / 2)
plate = s3d.cut(plate, slot)
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER, on=s3d.ring(3, HOLE_PATTERN_RADIUS, start=0, angle=240))
boss = s3d.at(s3d.cylinder("Mounting boss", 2 * BOSS_RADIUS, TOP_THICKNESS), x=BOSS_CENTER_X, z=BLOCK_LENGTH - TOP_THICKNESS / 2)
plate = s3d.join(plate, boss)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="cut")