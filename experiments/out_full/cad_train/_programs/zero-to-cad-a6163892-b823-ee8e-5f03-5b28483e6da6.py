import sand3d as s3d

PLATE_SIZE = 80.0
PLATE_THICKNESS = 8.0
PAD_SIZE = 30.0
PAD_HEIGHT = 5.0
HOLE_CLEARANCE = 4.5
HOLE_OFFSET = 25.0
CHAMFER_SIZE = 2.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_OFFSET = 5.0
FILLET_RADIUS = 1.0
UNION_OVERLAP = 0.01
BOOLEAN_MARGIN = 0.001

half = PLATE_SIZE / 2
plate = s3d.extrude("Plate", s3d.poly([(-half + CHAMFER_SIZE, -half), (half - CHAMFER_SIZE, -half), (half, -half + CHAMFER_SIZE), (half, half - CHAMFER_SIZE), (half - CHAMFER_SIZE, half), (-half + CHAMFER_SIZE, half), (-half, half - CHAMFER_SIZE), (-half, -half + CHAMFER_SIZE)]), PLATE_THICKNESS)
plate = s3d.at(plate, z=RIB_HEIGHT)
pad = s3d.box("RaisedPad", PAD_SIZE, PAD_SIZE, PAD_HEIGHT)
pad = s3d.at(pad, z=RIB_HEIGHT + PLATE_THICKNESS)
s3d.fillet(pad, FILLET_RADIUS, edges="top")
s3d.join(plate, pad)

rib_length = PLATE_SIZE - 2 * RIB_OFFSET
rib_center = PLATE_SIZE / 2 - RIB_OFFSET - RIB_WIDTH / 2

def rib(x, y, rz):
    piece = s3d.box("Rib", RIB_WIDTH, rib_length, RIB_HEIGHT + UNION_OVERLAP)
    return s3d.at(piece, x=x, y=y, z=0, rz=rz)

s3d.join(plate, rib(-rib_center, 0, 0), rib(rib_center, 0, 0), rib(0, -rib_center, 90), rib(0, rib_center, 90))
s3d.hole(plate, HOLE_CLEARANCE, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))