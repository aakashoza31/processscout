import sand3d as s3d

OUTER_RADIUS = 45.0
WALL_THICKNESS = 4.0
HEIGHT = 8.0
CHAMFER_DIST = 0.5
SLOT_WIDTH = 2.0
SLOT_LENGTH = 5.5
SLOT_RING_SPACING = 5.0
NUM_CIRCULAR_SLOTS = 3
BASE_SLOTS_PER_RING = 8
SLOT_INCREMENT = 4
MOUNT_HOLE_DIA = 6.0
BOSS_RADIUS = 8.0
FLANGE_THICKNESS = 1.0
FLANGE_MARGIN = 5.0
TOP_HOLE_DIA = 4.0
TOP_HOLE_OFFSET = 30.0

body = s3d.cylinder("body", 2 * OUTER_RADIUS, HEIGHT)
cavity = s3d.cylinder("cavity", 2 * (OUTER_RADIUS - WALL_THICKNESS), HEIGHT - WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.chamfer(body, CHAMFER_DIST, edges="top", angle=30)
boss = s3d.cylinder("boss", 2 * BOSS_RADIUS, HEIGHT)
s3d.join(body, boss)
flange = s3d.tube("flange", 2 * OUTER_RADIUS, 2 * (OUTER_RADIUS - FLANGE_MARGIN), FLANGE_THICKNESS)
s3d.join(body, flange)
s3d.hole(body, TOP_HOLE_DIA, on=s3d.grid(2, 2, 2 * TOP_HOLE_OFFSET, 2 * TOP_HOLE_OFFSET))
for n, radius in ((BASE_SLOTS_PER_RING, OUTER_RADIUS - WALL_THICKNESS / 2), (BASE_SLOTS_PER_RING + SLOT_INCREMENT, OUTER_RADIUS - WALL_THICKNESS / 2 - SLOT_RING_SPACING), (BASE_SLOTS_PER_RING + 2 * SLOT_INCREMENT, OUTER_RADIUS - WALL_THICKNESS / 2 - 2 * SLOT_RING_SPACING)):
    cutter = s3d.box("vent", WALL_THICKNESS + 0.2, SLOT_WIDTH, SLOT_LENGTH)
    cutter = s3d.at(cutter, z=HEIGHT / 2 - SLOT_LENGTH / 2, on=s3d.ring(n, radius))
    s3d.cut(body, cutter)
