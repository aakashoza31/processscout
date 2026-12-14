import sand3d as s3d
OUTER_RADIUS = 50.8
WALL_THICKNESS = 2.54
BODY_LENGTH = 254
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
END_THICKNESS = WALL_THICKNESS
body = s3d.cylinder("Hollow cylinder", 2 * OUTER_RADIUS, BODY_LENGTH)
cavity = s3d.at(s3d.cylinder("interior cavity", 2 * INNER_RADIUS, BODY_LENGTH - 2 * END_THICKNESS), z=END_THICKNESS)
s3d.cut(body, cavity)