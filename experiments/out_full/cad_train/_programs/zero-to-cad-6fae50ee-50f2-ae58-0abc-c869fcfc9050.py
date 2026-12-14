import sand3d as s3d
OUTER_RADIUS = 45
FRAME_HEIGHT = 30
WALL_THICKNESS = 4
PAD_RADIUS = 7
PAD_HEIGHT = 8
FILLET_RADIUS = 1.5
CONCAVE_CENTER_OFFSET = 6
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
CONCAVE_RADIUS = INNER_RADIUS - CONCAVE_CENTER_OFFSET
PAD_POSITION_RADIUS = INNER_RADIUS - PAD_RADIUS - 2
base = s3d.cylinder("base", OUTER_RADIUS * 2, FRAME_HEIGHT)
cavity = s3d.at(s3d.cylinder("cavity", INNER_RADIUS * 2, FRAME_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
base = s3d.cut(base, cavity)
sphere_cutter = s3d.at(s3d.sphere("concave cutter", CONCAVE_RADIUS * 2), z=-CONCAVE_RADIUS)
base = s3d.cut(base, sphere_cutter)
pads = s3d.fillet(s3d.cylinder("pad", PAD_RADIUS * 2, PAD_HEIGHT), FILLET_RADIUS)
pads = s3d.at(pads, z=FRAME_HEIGHT)
pads = s3d.at(pads, on=s3d.ring(4, PAD_POSITION_RADIUS))
base = s3d.join(base, pads)