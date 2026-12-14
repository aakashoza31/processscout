import sand3d as s3d
LENGTH = 60.0
WIDTH = 30.0
THICKNESS = 8.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 6.0
SLOT_OFFSET = LENGTH / 2 - SLOT_LENGTH / 2 - 5.0
HOLE_DIAMETER = 5.0
EDGE_MARGIN = 10.0
RIB_WIDTH = WIDTH - 10.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0
RIB_OFFSET1 = -LENGTH / 3
RIB_OFFSET2 = LENGTH / 3
CHAMFER_DISTANCE = 0.7
plate = s3d.box("Plate", LENGTH, WIDTH, THICKNESS)
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=WIDTH + THICKNESS, on=plate.face("side").move(x=SLOT_OFFSET, z=0))
s3d.hole(plate, HOLE_DIAMETER, on=[(-LENGTH / 2 + EDGE_MARGIN, 0), (0, 0), (LENGTH / 2 - EDGE_MARGIN, 0)])
rib = s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
s3d.join(plate, s3d.at(s3d.copy(rib), x=RIB_OFFSET1, z=0))
s3d.join(plate, s3d.at(rib, x=RIB_OFFSET2, z=0))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top", angle=30)