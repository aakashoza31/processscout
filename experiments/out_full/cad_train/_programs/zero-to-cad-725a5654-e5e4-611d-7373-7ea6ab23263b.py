import sand3d as s3d
OUTER_DIAMETER = 50.0
WALL_THICKNESS = 2.0
BODY_LENGTH = 80.0
PORT_DIAMETER = 20.0
RIB_COUNT = 6
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
rib_thickness = WALL_THICKNESS / 2
rib_height = BODY_LENGTH * 0.6
rib_center_radius = inner_radius - rib_thickness / 2
body = s3d.cylinder("body", OUTER_DIAMETER, BODY_LENGTH)
cavity = s3d.at(s3d.cylinder("cavity", inner_radius * 2, BODY_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
rib = s3d.box("rib", rib_thickness, rib_height, BODY_LENGTH)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_center_radius))
s3d.join(body, ribs)
s3d.hole(body, PORT_DIAMETER, depth=BODY_LENGTH + 2 * WALL_THICKNESS)