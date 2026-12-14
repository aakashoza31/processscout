import sand3d as s3d

PLATE_SIZE = 80.0
PLATE_THICKNESS = 8.0
FILLET_RADIUS = 4.0
POCKET_DIAMETER = 30.0
POCKET_DEPTH = 3.0
HOLE_DIAMETER = 6.0
HOLE_CIRCLE_RADIUS = 30.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 4.0
SLOT_RADIUS = 38.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 3.0
RIB_WIDTH = 4.0
RIB_LENGTH = 20.0
RIB_OFFSET = 10.0

plate = s3d.extrude("Part", s3d.rect(PLATE_SIZE, PLATE_SIZE), PLATE_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.pocket(plate, s3d.circle(POCKET_DIAMETER), depth=POCKET_DEPTH)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(4, HOLE_CIRCLE_RADIUS))
slot = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_HEIGHT, PLATE_THICKNESS), x=SLOT_RADIUS)
s3d.cut(plate, slot)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=-BOSS_HEIGHT)
rib_x = s3d.at(s3d.box("rib x", RIB_LENGTH, RIB_WIDTH, PLATE_THICKNESS), x=RIB_OFFSET)
rib_y = s3d.at(s3d.box("rib y", RIB_WIDTH, RIB_LENGTH, PLATE_THICKNESS), y=RIB_OFFSET)
s3d.join(plate, boss, rib_x, rib_y)