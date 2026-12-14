import sand3d as s3d

OUTER_RADIUS = 50.11
SCALLOP_RADIUS = 9.58
HEIGHT = 65.532
WALL_THICKNESS = 2.54
SCALLOP_COUNT = 10

outer = s3d.cylinder("outer", OUTER_RADIUS * 2, HEIGHT)
outer_tools = s3d.at(s3d.cylinder("outer scallop", SCALLOP_RADIUS * 2, HEIGHT + 2 * WALL_THICKNESS), on=s3d.ring(SCALLOP_COUNT, OUTER_RADIUS, start=90))
s3d.cut(outer, outer_tools)

inner_radius = OUTER_RADIUS - WALL_THICKNESS
inner_scallop_radius = SCALLOP_RADIUS - WALL_THICKNESS
cavity_depth = HEIGHT
cavity = s3d.at(s3d.cylinder("cavity", inner_radius * 2, cavity_depth), z=WALL_THICKNESS)
inner_tools = s3d.at(s3d.cylinder("inner scallop", inner_scallop_radius * 2, cavity_depth + 2 * WALL_THICKNESS), on=s3d.ring(SCALLOP_COUNT, OUTER_RADIUS, start=90), z=WALL_THICKNESS)
s3d.cut(cavity, inner_tools)
s3d.cut(outer, cavity)