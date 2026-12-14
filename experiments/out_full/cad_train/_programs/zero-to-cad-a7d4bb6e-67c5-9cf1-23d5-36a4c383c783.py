import sand3d as s3d

CAP_SIZE = 80.0
CAP_THICKNESS = 10.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 8.0
CORNER_FILLET_RADIUS = 5.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 10.0
WALL_THICKNESS = 5.0
POCKET_DEPTH = CAP_THICKNESS / 2.0

plate = s3d.extrude("Cap", s3d.rect(CAP_SIZE, CAP_SIZE, r=CORNER_FILLET_RADIUS), CAP_THICKNESS)
rib = s3d.extrude("Central_Rib", s3d.rect(RIB_WIDTH, RIB_WIDTH, r=CORNER_FILLET_RADIUS), RIB_HEIGHT, on=plate.face("top"))
s3d.chamfer(rib, CHAMFER_DISTANCE, edges="top")
plate = s3d.join(plate, rib)
s3d.hole(plate, HOLE_DIAMETER, depth=CAP_THICKNESS + RIB_HEIGHT, on=s3d.grid(2, 2, CAP_SIZE - 2 * HOLE_OFFSET, CAP_SIZE - 2 * HOLE_OFFSET))
s3d.pocket(plate, s3d.rect(CAP_SIZE - 2 * WALL_THICKNESS, CAP_SIZE - 2 * WALL_THICKNESS), depth=POCKET_DEPTH, on=plate.face("bottom"))