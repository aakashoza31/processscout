import sand3d as s3d
PLATE_WIDTH = 80.0
PLATE_DEPTH = 80.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 6.0
RIB_SPACING = 15.0
RIB_COUNT = 4
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
HOLE_MARGIN = 12.0
CHAMFER_SIZE = 1.0
plate = s3d.box("GridPlate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
rib_span = RIB_SPACING * (RIB_COUNT - 1)
rib_start = -rib_span / 2
xribs = s3d.at(s3d.box("XRib", RIB_WIDTH, PLATE_WIDTH, PLATE_THICKNESS), on=s3d.grid(RIB_COUNT, 1, RIB_SPACING), z=PLATE_THICKNESS)
yribs = s3d.at(s3d.box("YRib", PLATE_DEPTH, RIB_WIDTH, PLATE_THICKNESS), on=s3d.grid(RIB_COUNT, 1, RIB_SPACING).turn(rz=90), z=PLATE_THICKNESS)
s3d.join(plate, xribs, yribs)
hole_count = int((PLATE_WIDTH - 2 * HOLE_MARGIN) // HOLE_SPACING) + 1
hole_offset = -PLATE_WIDTH / 2 + HOLE_MARGIN + (hole_count - 1) * HOLE_SPACING / 2
holes = s3d.grid(hole_count, hole_count, HOLE_SPACING, HOLE_SPACING).move(x=hole_offset, y=hole_offset)
s3d.hole(plate, HOLE_DIAMETER, on=holes)
s3d.chamfer(plate, CHAMFER_SIZE, edges="bottom")