import sand3d as s3d
HANDLE_LENGTH = 80.0
HANDLE_WIDTH = 30.0
HANDLE_THICKNESS = 20.0
BULGE_RADIUS = 8.0
HOLE_DIAMETER = 8.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 10.0
RIB_SPACING = 12.0
POCKET_DEPTH = 5.0
CHAMFER_SIZE = 1.0

body = s3d.extrude("Handle", s3d.rect(HANDLE_WIDTH, HANDLE_THICKNESS), HANDLE_LENGTH)
bulges = s3d.at(s3d.cylinder("Profile bulge", BULGE_RADIUS * 2, HANDLE_LENGTH), on=s3d.grid(2, 2, HANDLE_WIDTH, HANDLE_THICKNESS))
s3d.join(body, bulges)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, HANDLE_LENGTH), on=s3d.grid(2, 1, HANDLE_WIDTH + RIB_WIDTH, 0))
s3d.join(body, ribs)
s3d.hole(body, HOLE_DIAMETER, depth=HANDLE_LENGTH + CHAMFER_SIZE * 2)
pocket_width = HANDLE_WIDTH / 2
pocket_height = HANDLE_THICKNESS - POCKET_DEPTH
pocket = s3d.at(s3d.box("Pocket", pocket_width, pocket_height, HANDLE_LENGTH / 2 + CHAMFER_SIZE * 2), z=0)
s3d.cut(body, pocket)
s3d.chamfer(body, CHAMFER_SIZE)