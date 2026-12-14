import sand3d as s3d
BODY_DIAMETER = 80.0
BODY_LENGTH = 60.0
WALL_THICKNESS = 5.0
INLET_DIAMETER = 30.0
INLET_LENGTH = 12.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 8.0
RIB_SPACING = 12.0
HOLE_DIAMETER = 6.0
HOLE_PATTERN_RADIUS = 25.0
HOLE_CHAMFER = 0.5
INNER_RADIUS = BODY_DIAMETER / 2 - WALL_THICKNESS
OUTER_RADIUS = BODY_DIAMETER / 2
CAVITY_DEPTH = BODY_LENGTH - 2 * WALL_THICKNESS
body = s3d.cylinder("outer_body", BODY_DIAMETER, BODY_LENGTH)
cavity = s3d.cylinder("internal_cavity", INNER_RADIUS * 2, CAVITY_DEPTH)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)
rib = s3d.tube("internal_rib", 2 * (INNER_RADIUS + RIB_THICKNESS / 2), 2 * (INNER_RADIUS - RIB_THICKNESS / 2), RIB_HEIGHT)
rib_1 = s3d.at(rib, z=WALL_THICKNESS + RIB_HEIGHT / 2)
rib_2 = s3d.at(s3d.copy(rib), z=WALL_THICKNESS + RIB_HEIGHT / 2 + RIB_SPACING)
rib_3 = s3d.at(s3d.copy(rib), z=WALL_THICKNESS + RIB_HEIGHT / 2 + 2 * RIB_SPACING)
rib_4 = s3d.at(s3d.copy(rib), z=WALL_THICKNESS + RIB_HEIGHT / 2 + 3 * RIB_SPACING)
s3d.join(body, rib_1, rib_2, rib_3, rib_4)