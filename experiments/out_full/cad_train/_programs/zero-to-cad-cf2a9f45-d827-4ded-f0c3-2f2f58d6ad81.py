import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 10.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_SPACING = 15.0
BLIND_HOLE_DIAMETER = 20.0
BLIND_HOLE_DEPTH = 7.0
CHAMFER_SIZE = 1.0
MOUNTING_HOLE_DIA = 5.0
MOUNTING_HOLE_RADIUS = 30.0
MOUNTING_HOLE_COUNT = 4

plate = s3d.cylinder("Plate", OUTER_DIAMETER, PLATE_THICKNESS)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_SPACING, RIB_HEIGHT), on=s3d.grid(5, 5, RIB_SPACING, RIB_SPACING))
s3d.join(plate, ribs)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")
s3d.hole(plate, MOUNTING_HOLE_DIA, on=s3d.ring(MOUNTING_HOLE_COUNT, MOUNTING_HOLE_RADIUS))
underside = s3d.Frame((0, 0, 0), normal=(0, 0, -1))
s3d.hole(plate, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=underside)