import sand3d as s3d

LENGTH = 80.0
WIDTH = 25.0
THICKNESS = 10.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0
SLOT_OFFSET_FROM_END = 20.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 8.0
RIB_SPACING = 5.0
RIB_EDGE_MARGIN = 3.0
HOLE_DIAMETER = 5.0
HOLE_CENTER_OFFSET = 15.0
TAP_THREAD_LENGTH = 8.0
CHAMFER_DIST = 1.0

slot_x = LENGTH / 2 - SLOT_OFFSET_FROM_END - SLOT_LENGTH / 2
available_width = WIDTH - 2 * RIB_EDGE_MARGIN
rib_count = int((available_width + RIB_SPACING) // (RIB_THICKNESS + RIB_SPACING))
rib_x = -LENGTH / 2 + RIB_EDGE_MARGIN + RIB_THICKNESS / 2
hole_x = -LENGTH / 2 + HOLE_CENTER_OFFSET

plate = s3d.box("Result", LENGTH, WIDTH, THICKNESS)
slot = s3d.box("side slot tool", SLOT_LENGTH, THICKNESS * 1.5, SLOT_WIDTH)
slot = s3d.at(slot, x=slot_x, y=WIDTH / 2 - THICKNESS / 4, z=(THICKNESS - SLOT_WIDTH) / 2)
s3d.cut(plate, slot)
ribs = s3d.box("underside rib tool", RIB_THICKNESS, RIB_HEIGHT, RIB_HEIGHT * 1.5)
ribs = s3d.at(ribs, on=s3d.grid(rib_count, 1, RIB_THICKNESS + RIB_SPACING), x=rib_x, z=-RIB_HEIGHT / 4)
s3d.cut(plate, ribs)
s3d.hole(plate, HOLE_DIAMETER, on=(hole_x, 0))