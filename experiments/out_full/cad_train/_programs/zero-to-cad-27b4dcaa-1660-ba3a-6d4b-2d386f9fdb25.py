import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
RIB_MARGIN = 5.0
RIB_LENGTH = 15.0
FILLET_RADIUS = 0.8
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 10.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
SLOT_SPACING = 20.0
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = PLATE_WIDTH - 2 * RIB_MARGIN
plate = s3d.at(s3d.box("plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS), y=7.5)
rib = s3d.at(s3d.box("rear rib", RIB_WIDTH, RIB_LENGTH, PLATE_THICKNESS), y=-30.0)
s3d.join(plate, rib)
slot_tool = s3d.extrude("slot cutters", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), PLATE_THICKNESS + 2 * CHAMFER_DISTANCE, both=True)
slots = s3d.at(slot_tool, on=s3d.grid(2, 1, SLOT_SPACING).move(x=-4.0, y=7.5))
s3d.cut(plate, slots)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_WIDTH - 2 * HOLE_OFFSET, PLATE_HEIGHT - 2 * HOLE_OFFSET).move(y=-12.5))