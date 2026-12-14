import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
SLOT_LENGTH = 70.0
SLOT_WIDTH = 8.0
SLOT_ANGLE = 45.0
SLOT_COUNT = 3
SLOT_SPACING = 20.0
HOLE_DIAMETER = 8.0
HOLE_OFFSET = 10.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 4.0
RIB_SPACING = 12.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0

base = s3d.box("base", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS + 2 * CHAMFER_DISTANCE)
slot = s3d.at(slot, z=-CHAMFER_DISTANCE, rz=SLOT_ANGLE)
s3d.cut(base, s3d.at(slot, on=s3d.grid(1, SLOT_COUNT, 0, SLOT_SPACING)))
s3d.fillet(base, FILLET_RADIUS, edges="side")
num_ribs = int((PLATE_LENGTH - RIB_SPACING) // RIB_SPACING)
rib_length = PLATE_WIDTH - 2 * HOLE_OFFSET
rib = s3d.box("rib", RIB_WIDTH, rib_length, RIB_HEIGHT + CHAMFER_DISTANCE)
rib = s3d.at(rib, z=PLATE_THICKNESS - CHAMFER_DISTANCE)
rib_frames = [s3d.Frame((x, 0, 0)) for x in (-44.0, -32.0, -20.0, -8.0, 4.0, 16.0, 28.0)]
s3d.join(base, s3d.at(rib, on=rib_frames))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * HOLE_OFFSET, PLATE_WIDTH - 2 * HOLE_OFFSET))
s3d.chamfer(base, CHAMFER_DISTANCE, edges="side", angle=45)