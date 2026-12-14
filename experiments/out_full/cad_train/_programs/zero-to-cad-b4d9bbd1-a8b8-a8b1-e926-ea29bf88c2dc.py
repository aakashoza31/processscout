import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 8.0
STEM_WIDTH = 20.0
STEM_HEIGHT = 30.0
HOLE_DIAMETER = 8.0
HOLE_OFFSET = 15.0
CHAMFER_DIST = 1.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0
RIB_SPACING = 20.0

plate = s3d.at(s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), y=-15)
stem = s3d.at(s3d.box("stem", STEM_WIDTH, STEM_HEIGHT, PLATE_THICKNESS), y=20)
part = s3d.join(plate, stem)
rib_length = PLATE_WIDTH - 2 * HOLE_OFFSET
rib_count = int((PLATE_LENGTH - 2 * HOLE_OFFSET) / RIB_SPACING)
rib_cut = s3d.box("rib cut", RIB_THICKNESS, rib_length, RIB_HEIGHT + PLATE_THICKNESS / 10)
rib_cut = s3d.at(rib_cut, y=-15, z=-PLATE_THICKNESS / 10)
rib_cut = s3d.at(rib_cut, on=s3d.grid(rib_count, 1, RIB_SPACING))
s3d.cut(part, rib_cut)
s3d.hole(part, HOLE_DIAMETER, on=[(-PLATE_LENGTH / 4, -15), (PLATE_LENGTH / 4, -15), (0, 20)], csk=(HOLE_DIAMETER + 2 * CHAMFER_DIST, 90))
s3d.chamfer(part, CHAMFER_DIST, edges="top")