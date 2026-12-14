import sand3d as s3d

WIDTH = 80.0
DEPTH = 80.0
THICKNESS = 10.0
BLIND_HOLE_DIA = 30.0
BLIND_HOLE_DEPTH = 7.0
VENT_SLOT_WIDTH = 8.0
VENT_SLOT_LENGTH = 30.0
VENT_SLOT_MARGIN = 5.0
RIB_THICKNESS = 3.0
RIB_WIDTH = 6.0
CHAMFER = 1.0

slot_offset = WIDTH / 2 - VENT_SLOT_MARGIN - VENT_SLOT_LENGTH / 2
plate = s3d.box("Plate", WIDTH, DEPTH, THICKNESS)
s3d.hole(plate, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=s3d.Frame((0, 0, THICKNESS)))
slots = s3d.extrude("Slot cutter", s3d.rect(VENT_SLOT_WIDTH, VENT_SLOT_LENGTH), THICKNESS + RIB_THICKNESS + 2 * CHAMFER)
s3d.cut(plate, s3d.at(slots, x=slot_offset, z=-CHAMFER), s3d.at(s3d.copy(slots), x=-slot_offset, z=-CHAMFER), s3d.at(s3d.copy(slots), y=slot_offset, rz=90, z=-CHAMFER), s3d.at(s3d.copy(slots), y=-slot_offset, rz=90, z=-CHAMFER))
x_rib = s3d.at(s3d.box("X rib", WIDTH, RIB_WIDTH, RIB_THICKNESS), z=THICKNESS)
y_rib = s3d.at(s3d.box("Y rib", RIB_WIDTH, DEPTH, RIB_THICKNESS), z=THICKNESS + RIB_THICKNESS)
s3d.join(plate, x_rib, y_rib)
s3d.chamfer(plate, CHAMFER, angle=1)