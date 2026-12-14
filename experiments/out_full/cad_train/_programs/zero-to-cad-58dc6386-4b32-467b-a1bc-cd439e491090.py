import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 6.0
OVAL_WIDTH = 30.0
OVAL_HEIGHT = 20.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
RIB_MARGIN = 5.0
RIB_SPACING = 12.0
NUM_RIBS = 3
HOLE_DIAMETER = 4.0
HOLE_OFFSET_X = 25.0
CHAMFER_DIST = 0.8

plate = s3d.extrude("Parametric ribbed plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.pocket(plate, s3d.ellipse(OVAL_WIDTH, OVAL_HEIGHT), depth=PLATE_THICKNESS)

def rib(y):
    part = s3d.extrude("rib", s3d.rect(PLATE_LENGTH - 2 * RIB_MARGIN, RIB_THICKNESS), RIB_HEIGHT)
    s3d.chamfer(part, CHAMFER_DIST, edges="top")
    return s3d.at(part, y=y, z=PLATE_THICKNESS)

ribs = [rib(-RIB_SPACING), rib(0), rib(RIB_SPACING)]
s3d.join(plate, ribs)
holes = s3d.grid(2, NUM_RIBS, 2 * HOLE_OFFSET_X, RIB_SPACING, on=s3d.Frame((0, 0, PLATE_THICKNESS + RIB_HEIGHT)))
s3d.hole(plate, HOLE_DIAMETER, depth=PLATE_THICKNESS + RIB_HEIGHT, on=holes)