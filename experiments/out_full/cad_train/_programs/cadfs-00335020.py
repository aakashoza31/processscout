import sand3d as s3d

OUTER_RADIUS = 5
INNER_RADIUS = 2.5
BODY_DEPTH = 65
FIRST_EXTENSION = 2.5
SECOND_EXTENSION = 67.5
SEGMENT_COUNT = 96

body = s3d.cylinder("ParametricSolid", 2 * OUTER_RADIUS, BODY_DEPTH)
body = s3d.at(body, z=FIRST_EXTENSION)
core = s3d.cylinder("Core", 2 * INNER_RADIUS, BODY_DEPTH + FIRST_EXTENSION + (SECOND_EXTENSION - BODY_DEPTH))
s3d.join(body, core)