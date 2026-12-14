import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 10.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 8.0
EDGE_OFFSET = 20.0
HOLE_DIAMETER = 6.0
RIB_WIDTH = 10.0
RIB_LENGTH = 50.0
RIB_HEIGHT = 5.0
CHAMFER_DISTANCE = 1.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE)
plate = s3d.at(plate, z=RIB_HEIGHT)
slot_tool = s3d.extrude("slot_tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2)
slot_cuts = s3d.at(slot_tool, on=[
    s3d.Frame((-(PLATE_LENGTH / 2 - EDGE_OFFSET - SLOT_LENGTH / 2), PLATE_WIDTH / 2 - SLOT_WIDTH / 2, RIB_HEIGHT - 1)),
    s3d.Frame((PLATE_LENGTH / 2 - EDGE_OFFSET - SLOT_LENGTH / 2, PLATE_WIDTH / 2 - SLOT_WIDTH / 2, RIB_HEIGHT - 1)),
    s3d.Frame((PLATE_LENGTH / 2 - SLOT_WIDTH / 2, 0, RIB_HEIGHT - 1)),
    s3d.Frame((0, -(PLATE_WIDTH / 2 - EDGE_OFFSET - SLOT_LENGTH / 2), RIB_HEIGHT - 1)),
    s3d.Frame((-(PLATE_LENGTH / 2 - SLOT_WIDTH / 2), 0, RIB_HEIGHT - 1)),
])
s3d.cut(plate, slot_cuts)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH / 2 - EDGE_OFFSET, PLATE_WIDTH / 2 - EDGE_OFFSET))
rib = s3d.at(s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=0)
s3d.join(plate, rib)