import sand3d as s3d

PLATE_DIAMETER = 80.0
PLATE_THICKNESS = 8.0
CENTRAL_HOLE_DIA = 12.0
POCKET_DEPTH = 4.0
POCKET_DIA = 6.0
CHAMFER_SIZE = 0.8
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_PITCH = 30.0
CUT_RIB_DEPTH = 2.0
CUT_RIB_WIDTH = 4.0
CUT_RIB_LENGTH = 12.0
RIB_SPACING = 20.0

plate = s3d.cylinder("Plate", PLATE_DIAMETER, PLATE_THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIA)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, MOUNT_HOLE_PITCH, MOUNT_HOLE_PITCH))
pocket_x = PLATE_DIAMETER / 2 - POCKET_DIA / 2 - 2.0
s3d.pocket(plate, s3d.circle(POCKET_DIA), depth=POCKET_DEPTH, on=s3d.Frame((pocket_x, 0, PLATE_THICKNESS)))
rib_count = int((PLATE_DIAMETER - 2 * CENTRAL_HOLE_DIA) // RIB_SPACING)
rib_tool = s3d.box("Rib cut", CUT_RIB_WIDTH, CUT_RIB_LENGTH, CUT_RIB_DEPTH + CHAMFER_SIZE)
ribs = s3d.at(rib_tool, on=s3d.ring(rib_count, 0), z=PLATE_THICKNESS - CUT_RIB_DEPTH - CHAMFER_SIZE)
s3d.cut(plate, ribs)
s3d.chamfer(plate, CHAMFER_SIZE, angle=80.0)