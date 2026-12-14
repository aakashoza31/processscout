import sand3d as s3d

OUTER_DIAMETER = 100.0
WALL_THICKNESS = 5.0
PLATE_THICKNESS = 4.0
SLOT_WIDTH = 3.0
SLOT_LENGTH = 60.0
HOLE_RADIUS = 2.5
NUM_HOLES = 11
TOP_CHAMFER = 0.5
BOSS_OFFSET = 1.0
BOSS_HEIGHT = 2.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
mid_radius = outer_radius - WALL_THICKNESS / 2
plate = s3d.cylinder("Parametric plate", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.hole(plate, inner_radius * 2)
s3d.chamfer(plate, TOP_CHAMFER, edges="top")
boss = s3d.at(s3d.cylinder("Reinforcing boss", OUTER_DIAMETER - 2 * BOSS_OFFSET, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.ring(NUM_HOLES, mid_radius))