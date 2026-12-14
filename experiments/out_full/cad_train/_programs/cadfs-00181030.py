import sand3d as s3d

OUTER_RADIUS = 58
BODY_DEPTH = 30
WALL_THICKNESS = 3
FRONT_FILLET_RADIUS = 2
CENTER_HOLE_DIAMETER = 14
SMALL_HOLE_DIAMETER = 5
HOLE_COUNT = 5
OUTER_HOLE_RADIUS = 50
INNER_HOLE_RADIUS = 25

part = s3d.cylinder("Part", 2 * OUTER_RADIUS, BODY_DEPTH)
s3d.fillet(part, FRONT_FILLET_RADIUS, edges="top")
cavity_radius = OUTER_RADIUS - WALL_THICKNESS
cavity_depth = BODY_DEPTH - WALL_THICKNESS
s3d.pocket(part, s3d.circle(2 * cavity_radius), depth=cavity_depth, on=part.face("bottom"))
s3d.hole(part, CENTER_HOLE_DIAMETER)
outer_holes = s3d.ring(HOLE_COUNT, OUTER_HOLE_RADIUS, start=90)
inner_holes = s3d.ring(HOLE_COUNT, INNER_HOLE_RADIUS, start=126)
s3d.hole(part, SMALL_HOLE_DIAMETER, on=outer_holes)
s3d.hole(part, SMALL_HOLE_DIAMETER, on=inner_holes)