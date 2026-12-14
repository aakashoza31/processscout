import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 7.0
EDGE_CHAMFER = 2.0
RIB_WIDTH = 5.0
RIB_DEPTH = 12.0
RIB_PROTRUDE = 3.0
RIB_SPACING = 15.0
RIB_MARGIN = 10.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_X = 30.0
HOLE_OFFSET_Y = 15.0

rib_count_x = int((PLATE_LENGTH - 2 * RIB_MARGIN) / RIB_SPACING) + 1
x_start = -PLATE_LENGTH / 2 + RIB_MARGIN
plate = s3d.box("Parametric plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
plate = s3d.chamfer(plate, EDGE_CHAMFER)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_PROTRUDE), on=s3d.grid(rib_count_x, 1, RIB_SPACING), x=x_start + (rib_count_x - 1) * RIB_SPACING / 2, z=PLATE_THICKNESS)
plate = s3d.join(plate, ribs)
plate = s3d.hole(plate, HOLE_DIAMETER, on=[(-HOLE_OFFSET_X, -HOLE_OFFSET_Y), (-HOLE_OFFSET_X, HOLE_OFFSET_Y), (HOLE_OFFSET_X, -HOLE_OFFSET_Y), (HOLE_OFFSET_X, HOLE_OFFSET_Y)])