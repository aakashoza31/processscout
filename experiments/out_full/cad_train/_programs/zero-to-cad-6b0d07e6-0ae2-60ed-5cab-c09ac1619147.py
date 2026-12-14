import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
HOLE_DIAMETER = 5.0
CLEARANCE = 0.5
HOLE_COUNT = 12
HOLE_CIRCLE_RADIUS = 30.0
SLOT_LENGTH = 60.0
SLOT_WIDTH = 10.0
CHAMFER_SIZE = 0.7
RIB_THICKNESS = 2.0
RIB_HEIGHT = 2.0
RIB_SPACING = 20.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
s3d.at(plate, z=0)
# Centre the five-millimetre plate about z=0 to match the underside rib placement.
s3d.transform(plate, z=-PLATE_THICKNESS / 2)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(5, 4, RIB_SPACING, RIB_SPACING), z=-RIB_HEIGHT)
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIAMETER + 2 * CLEARANCE, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS))
slot = s3d.extrude("Slot tool", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2 * RIB_HEIGHT)
s3d.at(slot, z=-PLATE_THICKNESS / 2 - RIB_HEIGHT)
s3d.cut(plate, slot)