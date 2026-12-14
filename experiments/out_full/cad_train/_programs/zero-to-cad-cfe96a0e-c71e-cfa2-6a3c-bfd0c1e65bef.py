import sand3d as s3d

FRAME_LENGTH = 80.0
FRAME_WIDTH = 50.0
FRAME_THICKNESS = 5.0
EDGE_CLEARANCE = 5.0
WEB_HEIGHT = 30.0
WEB_THICKNESS = 8.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 4.0
RIB_SPACING = 8.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 12.0
NUM_HOLES = 3
CHAMFER_DIST = 1.0

base = s3d.extrude("Base", s3d.rect(FRAME_LENGTH, FRAME_WIDTH), FRAME_THICKNESS)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, 10, 10))
web = s3d.at(s3d.box("Web", WEB_THICKNESS, FRAME_WIDTH - 2 * EDGE_CLEARANCE, WEB_HEIGHT), z=FRAME_THICKNESS)
s3d.join(base, web)

def rib(y):
    return s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, WEB_THICKNESS + 0.2), y=y, z=FRAME_THICKNESS + RIB_HEIGHT / 2)

s3d.join(base, rib(-22.0), rib(-14.0), rib(-6.0))
detached_rib = rib(-30.0)
s3d.chamfer(base, CHAMFER_DIST, angle=1)
s3d.chamfer(detached_rib, CHAMFER_DIST, angle=1)