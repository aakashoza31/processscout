import sand3d as s3d

PLATE_WIDTH = 100.0
PLATE_DEPTH = 80.0
PLATE_THICKNESS = 5.0
CORNER_FILLET = 8.0
EDGE_CHAMFER = 0.5
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 5.0
HOLE_RADIUS = 4.0
HOLE_RADIUS_SPACING = 30.0
SLOT_LENGTH = 25.0
SLOT_WIDTH = 5.0
SLOT_ANGLE = 0.0
TOP_EDGE_CHAMFER = 0.3

plate = s3d.at(s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=CORNER_FILLET), PLATE_THICKNESS), z=PLATE_THICKNESS)
s3d.chamfer(plate, EDGE_CHAMFER, angle=45)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.ring(6, HOLE_RADIUS_SPACING))
s3d.pocket(plate, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=PLATE_THICKNESS, on=plate.face("top"))
s3d.pocket(plate, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=PLATE_THICKNESS, on=plate.face("top").turn(rz=60))
s3d.chamfer(plate, TOP_EDGE_CHAMFER, edges="top")
boss = s3d.cylinder("underside boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
s3d.join(plate, boss)
