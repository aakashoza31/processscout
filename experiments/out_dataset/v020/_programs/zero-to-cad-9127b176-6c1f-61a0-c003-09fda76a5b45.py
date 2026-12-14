import sand3d as s3d

OVERALL_DIAMETER = 40.0
HEIGHT = 30.0
SKIRT_THICKNESS = 2.5
BASE_HEIGHT = 5.0
RIB_COUNT = 6
RIB_HEIGHT = 3.0
RIB_RADIUS = 1.5
CLEARANCE_HOLE_DIA = 3.0
CLEARANCE_HOLE_SPACING = 12.0
BEVEL_CHAMFER = 1.0

outer_radius = OVERALL_DIAMETER / 2
inner_radius = outer_radius - SKIRT_THICKNESS
rib_center_radius = outer_radius - SKIRT_THICKNESS / 2
base = s3d.at(s3d.tube("Knob", OVERALL_DIAMETER, 2 * inner_radius, BASE_HEIGHT), z=1.5)
rib = s3d.cone("Rib", 2 * (RIB_RADIUS - BEVEL_CHAMFER), BEVEL_CHAMFER, d2=2 * RIB_RADIUS)
upper_rib = s3d.at(s3d.cylinder("Rib upper", 2 * RIB_RADIUS, RIB_HEIGHT - BEVEL_CHAMFER), z=BEVEL_CHAMFER)
s3d.join(rib, upper_rib)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_center_radius))
s3d.join(base, ribs)