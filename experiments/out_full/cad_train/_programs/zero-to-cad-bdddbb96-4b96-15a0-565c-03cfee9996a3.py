import sand3d as s3d

OUTER_RADIUS = 45.0
INNER_RADIUS = 12.0
PLATE_THICKNESS = 5.0
COUNTERBORE_RADIUS = 8.0
COUNTERBORE_DEPTH = 3.0
CHAMFER_SIZE = 0.5
RIB_COUNT = 8
RIB_WIDTH = 4.0
RIB_HEIGHT = 1.5
RIB_THICKNESS = 2.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 20.0
SLOT_COUNT = 4
SLOT_EXTRA_DEPTH = 1.0
SLOT_Z_OFFSET = -0.5

plate = s3d.cylinder("Plate", OUTER_RADIUS * 2, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top bottom", angle=45.0)
s3d.hole(plate, COUNTERBORE_RADIUS * 2, depth=COUNTERBORE_DEPTH, on=s3d.Frame((0, 0, 0)), cbore=(COUNTERBORE_RADIUS * 2, COUNTERBORE_DEPTH))
slot_tool = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + SLOT_EXTRA_DEPTH)
slot_frames = s3d.ring(SLOT_COUNT, OUTER_RADIUS - SLOT_LENGTH / 2 - CHAMFER_SIZE)
slots = s3d.at(slot_tool, on=slot_frames, z=SLOT_Z_OFFSET)
s3d.cut(plate, slots)
