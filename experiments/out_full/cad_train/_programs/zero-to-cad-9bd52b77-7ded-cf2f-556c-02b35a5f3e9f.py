import sand3d as s3d

LARGE_RADIUS = 30
SMALL_RADIUS = 12
PIPE_THICKNESS = 4
UNION_LENGTH_FACTOR = 2
INTERNAL_FILLET_RADIUS = 2
COUNTERBORE_DIAMETER = 10
COUNTERBORE_DEPTH = 6
CLAMP_HOLE_DIAMETER = 5

large_length = LARGE_RADIUS * UNION_LENGTH_FACTOR
small_length = SMALL_RADIUS * UNION_LENGTH_FACTOR
large_inner_radius = LARGE_RADIUS - PIPE_THICKNESS
small_inner_radius = SMALL_RADIUS - PIPE_THICKNESS
inner_large_length = large_length - 2 * PIPE_THICKNESS
inner_small_length = small_length - 2 * PIPE_THICKNESS
through_hole_length = large_length + 2 * PIPE_THICKNESS

large_outer = s3d.at(s3d.cylinder("large outer", 2 * LARGE_RADIUS, large_length), ry=90, x=-LARGE_RADIUS / 2, z=LARGE_RADIUS)
small_outer = s3d.at(s3d.cylinder("small outer", 2 * SMALL_RADIUS, small_length), x=-LARGE_RADIUS / 2, z=LARGE_RADIUS)
s3d.join(large_outer, small_outer)
large_inner = s3d.at(s3d.cylinder("large cavity", 2 * large_inner_radius, inner_large_length), ry=90, x=-LARGE_RADIUS / 2 + PIPE_THICKNESS, z=LARGE_RADIUS)
small_inner = s3d.at(s3d.cylinder("small cavity", 2 * small_inner_radius, inner_small_length), x=-LARGE_RADIUS / 2, z=LARGE_RADIUS + PIPE_THICKNESS)
s3d.join(large_inner, small_inner)
s3d.cut(large_outer, large_inner)
s3d.hole(large_outer, CLAMP_HOLE_DIAMETER, on=s3d.Frame((large_length / 2, 0, LARGE_RADIUS), normal=(-1, 0, 0)), depth=through_hole_length, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))