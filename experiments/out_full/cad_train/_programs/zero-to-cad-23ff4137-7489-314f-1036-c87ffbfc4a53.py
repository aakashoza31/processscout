import sand3d as s3d

PLATE_WIDTH = 80
PLATE_DEPTH = 60
PLATE_THICKNESS = 5
EDGE_FILLET = 3
CHAMFER_SIZE = 0.5
SLOT_LENGTH = 40
SLOT_WIDTH = 8
SLOT_SPACING = 30
RING_RADIUS = 20
HOLE_COUNT = 8
RING_HOLE_RADIUS = 2
BOSS_SLOT_LENGTH = 30
BOSS_SLOT_WIDTH = 10
BOSS_SLOT_OFFSET_X = -20
BOSS_SLOT_OFFSET_Y = -10
BOSS_WIDTH = 15
BOSS_LENGTH = 20
BOSS_HEIGHT = 4

plate = s3d.at(s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=EDGE_FILLET), PLATE_THICKNESS), z=4)
s3d.pocket(plate, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=PLATE_THICKNESS, on=plate.face("top").move(x=-SLOT_SPACING / 2))
s3d.pocket(plate, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=PLATE_THICKNESS, on=plate.face("top").move(x=SLOT_SPACING / 2))
s3d.hole(plate, 2 * RING_HOLE_RADIUS, on=s3d.ring(HOLE_COUNT, RING_RADIUS))
s3d.pocket(plate, s3d.slot(BOSS_SLOT_LENGTH, BOSS_SLOT_WIDTH), depth=PLATE_THICKNESS, on=plate.face("top").move(x=BOSS_SLOT_OFFSET_X, y=BOSS_SLOT_OFFSET_Y))
boss = s3d.extrude("boss", s3d.rect(BOSS_WIDTH, BOSS_LENGTH), BOSS_HEIGHT)
s3d.join(plate, boss)
s3d.chamfer(plate, CHAMFER_SIZE, angle=30)