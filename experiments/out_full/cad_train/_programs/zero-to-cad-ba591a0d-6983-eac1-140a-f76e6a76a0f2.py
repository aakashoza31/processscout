import sand3d as s3d

WIDTH = 60.0
HEIGHT = 40.0
THICKNESS = 8.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 35.0
FILLET_RADIUS = 3.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
TOP_EXTENSION = 12.0
TOP_EXTENSION_HEIGHT = 6.0

plate = s3d.extrude("Part", s3d.rect(WIDTH, HEIGHT), THICKNESS)
slot = s3d.extrude("slot tool", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS + TOP_EXTENSION_HEIGHT + 2.0)
slot = s3d.at(slot, z=-1.0)
s3d.cut(plate, slot)
extension = s3d.at(s3d.box("Top extension", WIDTH, TOP_EXTENSION, TOP_EXTENSION_HEIGHT), z=THICKNESS)
s3d.join(plate, extension)
s3d.hole(plate, HOLE_DIAMETER, on=[(-WIDTH / 2 + HOLE_SPACING, 0), (WIDTH / 2 - HOLE_SPACING, 0)])