import sand3d as s3d

BODY_DIAMETER = 80.0
BODY_LENGTH = 100.0
WALL_THICKNESS = 6.0
THROUGH_HOLE_DIA = 20.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
RIB_COUNT = 12
CHAMFER_BASE = 3.0
SPLINE_PITCH = 20.0
SPLINE_WIDTH = 8.0
SPLINE_HEIGHT = 4.0

outer_radius = BODY_DIAMETER / 2
inner_diameter = BODY_DIAMETER - 2 * WALL_THICKNESS
body = s3d.cylinder("Body", BODY_DIAMETER, BODY_LENGTH)
cavity = s3d.at(s3d.cylinder("cavity", inner_diameter, BODY_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, THROUGH_HOLE_DIA, depth=WALL_THICKNESS, on=s3d.bbox(body, "+Z"))
rib_center_radius = outer_radius - WALL_THICKNESS / 2 - RIB_HEIGHT / 2
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, BODY_LENGTH), z=-BODY_LENGTH / 2)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_center_radius))
s3d.join(body, ribs)
s3d.chamfer(body, CHAMFER_BASE, angle=30)