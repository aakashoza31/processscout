import sand3d as s3d

HANDLE_LENGTH = 80.0
HANDLE_WIDTH = 30.0
HANDLE_THICKNESS = 20.0
OUTER_FILLET_RADIUS = 4.0
EDGE_CHAMFER = 1.5
POCKET_LENGTH = 30.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = 12.0
POCKET_OFFSET = 40.0
SENSOR_HOLE_DIAMETER = 8.0
SENSOR_HOLE_OFFSET = 5.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 10.0
RIB_DEPTH = 2.0
RIB_SPACING = 12.0
RIB_MARGIN = 10.0

base = s3d.extrude("Handle", s3d.rect(HANDLE_LENGTH, HANDLE_WIDTH, r=OUTER_FILLET_RADIUS), HANDLE_THICKNESS)
s3d.chamfer(base, EDGE_CHAMFER, edges="bottom")

pocket_center_x = -HANDLE_LENGTH / 2 + POCKET_OFFSET + POCKET_LENGTH / 2
pocket = s3d.at(s3d.extrude("Pocket", s3d.rect(POCKET_LENGTH, POCKET_HEIGHT), POCKET_DEPTH), x=pocket_center_x, y=HANDLE_WIDTH / 2 - POCKET_DEPTH, z=0, rx=-90)
s3d.cut(base, pocket)

rib_count = int((HANDLE_LENGTH - 2 * RIB_MARGIN) // RIB_SPACING)
ribs = s3d.at(s3d.extrude("Rib cutter", s3d.rect(RIB_WIDTH, RIB_DEPTH), RIB_HEIGHT / 2), on=s3d.grid(rib_count, 1, RIB_SPACING).move(y=HANDLE_WIDTH / 2 - RIB_DEPTH), z=0)
s3d.cut(base, ribs)