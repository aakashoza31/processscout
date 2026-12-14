import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 50.0
PLATE_THICKNESS = 5.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 12.0
HOLE_COUNT = 5
FILLET_RADIUS = 1.0
KEYHOLE_CIRCLE_DIA = 12.0
KEYHOLE_SLOT_WIDTH = 4.0
KEYHOLE_SLOT_LENGTH = 14.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.transform(plate, z=PLATE_THICKNESS / 2)
s3d.hole(plate, HOLE_DIAMETER / 2, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING))
s3d.hole(plate, KEYHOLE_CIRCLE_DIA, on=(0, -PLATE_HEIGHT / 4))
slot = s3d.at(s3d.box("Keyhole slot", KEYHOLE_SLOT_LENGTH, KEYHOLE_SLOT_WIDTH, PLATE_THICKNESS * 2), y=-PLATE_HEIGHT / 4)
s3d.cut(plate, slot)
s3d.pocket(plate, s3d.rect(PLATE_WIDTH / 2, PLATE_HEIGHT / 3), depth=PLATE_THICKNESS / 2, on=plate.face("bottom").move(x=-PLATE_WIDTH / 4))
s3d.fillet(plate, FILLET_RADIUS, edges="top")