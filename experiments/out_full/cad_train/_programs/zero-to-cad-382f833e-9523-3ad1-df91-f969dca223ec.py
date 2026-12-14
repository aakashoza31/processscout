import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 6.0
RIB_HEIGHT = 12.0
RIB_WIDTH = 6.0
RIB_SPACING = 8.0
RIB_COUNT = 4
BOLT_HOLE_DIAMETER = 5.0
CHAMFER_DISTANCE = 0.8

base = s3d.box("Part", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.hole(base, BOLT_HOLE_DIAMETER)
s3d.cut(base, s3d.box("rectangle opening", 12.0, 6.0, BASE_THICKNESS + RIB_HEIGHT))
rib_spacing_total = BASE_LENGTH - 2 * RIB_SPACING
rib_x_spacing = rib_spacing_total / (RIB_COUNT - 1)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, BASE_WIDTH - 2 * RIB_SPACING, RIB_HEIGHT), on=s3d.grid(RIB_COUNT, 1, rib_x_spacing), z=BASE_THICKNESS)
s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER_DISTANCE)