import sand3d as s3d

JAW_LENGTH = 80.0
JAW_WIDTH = 30.0
JAW_THICKNESS = 8.0
RIDGE_HEIGHT = 3.0
RIDGE_WIDTH = 12.0
RIDGE_OFFSET = 20.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 25.0
NUM_HOLES = 3
CHAMFER_DIST = 0.8
FILLET_RADIUS = 0.5
RIB_HEIGHT = 2.0
RIB_WIDTH = 6.0
RIB_SPACING = 12.0
SLOT_DEPTH = 2.0
SLOT_MARGIN = 10.0

jaw = s3d.box("Jaw", JAW_LENGTH, JAW_WIDTH, JAW_THICKNESS)
jaw = s3d.at(jaw, y=2)
s3d.pocket(jaw, s3d.rect(JAW_LENGTH - 2 * SLOT_MARGIN, JAW_WIDTH - 2 * SLOT_MARGIN), depth=SLOT_DEPTH, on=jaw.face("top"))
s3d.hole(jaw, HOLE_DIAMETER, on=s3d.Frame((0, 2, 4), normal=(1, 0, 0), up=(0, 0, 1)))
ridge = s3d.box("Ridge", JAW_LENGTH - 2 * RIDGE_OFFSET, RIDGE_WIDTH, RIDGE_HEIGHT)
ridge = s3d.at(ridge, x=20, y=2, z=JAW_THICKNESS)
s3d.join(jaw, ridge)
rib = s3d.box("Rib", RIB_SPACING, RIB_WIDTH, RIB_HEIGHT)
rib = s3d.at(rib, y=-14, z=4)
s3d.join(jaw, rib)
s3d.chamfer(jaw, CHAMFER_DIST, edges="side", angle=30)