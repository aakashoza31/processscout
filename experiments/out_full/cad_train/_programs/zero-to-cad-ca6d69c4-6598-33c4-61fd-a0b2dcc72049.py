import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 50.0
BASE_THICKNESS = 6.0
FLANGE_WIDTH = 12.0
RIB_HEIGHT = 2.0
HEX_PITCH = 12.0
HEX_RADIUS = 5.0
CHAMFER_DISTANCE = 0.5

outer_radius = OUTER_DIAMETER / 2
flange_outer_radius = outer_radius + FLANGE_WIDTH
rib_inner_radius = flange_outer_radius - 2.0

base = s3d.cylinder("perforated_cover", OUTER_DIAMETER, BASE_THICKNESS)
flange = s3d.tube("flange", flange_outer_radius * 2, OUTER_DIAMETER, BASE_THICKNESS)
s3d.join(base, flange)
rim = s3d.at(s3d.tube("raised_rim", flange_outer_radius * 2, rib_inner_radius * 2, RIB_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, rim)