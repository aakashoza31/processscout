import sand3d as s3d
PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 6.0
WALL_THICKNESS = 2.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0
HOLE_RADIUS = 3.5
CHAMFER_SIZE = 0.5
SLOT_WIDTH = 4.0
SLOT_LENGTH = 40.0
TRI_SIDE = 30.0

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(PLATE_WIDTH - 2 * WALL_THICKNESS, PLATE_DEPTH - 2 * WALL_THICKNESS), depth=PLATE_THICKNESS)
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, PLATE_DEPTH), RIB_HEIGHT), z=0)
s3d.join(plate, rib)
slot = s3d.at(s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH + 2 * CHAMFER_SIZE, SLOT_WIDTH), PLATE_THICKNESS + RIB_HEIGHT + 2 * CHAMFER_SIZE), z=-CHAMFER_SIZE)
s3d.cut(plate, slot)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")