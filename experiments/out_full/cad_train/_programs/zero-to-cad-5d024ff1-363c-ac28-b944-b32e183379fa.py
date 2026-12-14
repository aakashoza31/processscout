import sand3d as s3d

OUTER_DIAMETER = 50
THICKNESS = 5
BLIND_HOLE_DIA = 4
BLIND_HOLE_DEPTH = 3
CLEARANCE_HOLE_DIA = 0.9
CLEARANCE_HOLE_COUNT = 8
CLEARANCE_HOLE_RADIUS = 20
FILLET_RADIUS = 0.2
RIB_WIDTH = 4
RIB_THICKNESS = 1.2
RIB_LENGTH = 30
RIB_OFFSET = 5

plate = s3d.cylinder("plate", OUTER_DIAMETER, THICKNESS)
ribs = s3d.at(s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_THICKNESS), on=[s3d.Frame((RIB_OFFSET, 0, 0)), s3d.Frame((-RIB_OFFSET, 0, 0)), s3d.Frame((0, RIB_OFFSET, 0), normal=(0, 0, 1), up=(0, 1, 0)), s3d.Frame((0, -RIB_OFFSET, 0), normal=(0, 0, 1), up=(0, 1, 0))])
s3d.join(plate, ribs)
s3d.hole(plate, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=(0, 0, THICKNESS))
s3d.hole(plate, CLEARANCE_HOLE_DIA, on=s3d.ring(CLEARANCE_HOLE_COUNT, CLEARANCE_HOLE_RADIUS))