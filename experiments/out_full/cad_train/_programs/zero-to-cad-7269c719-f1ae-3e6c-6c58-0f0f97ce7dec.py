import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 30.0
HEIGHT = 70.0
SPLIT_GAP = 1.5
RING_THICKNESS = 4.0
RING_HEIGHT = 10.0
HOLE_DIA = 5.0

wall_thickness = OUTER_RADIUS - INNER_RADIUS
ring_center_z = HEIGHT / 2
hole_circle_radius = OUTER_RADIUS - wall_thickness / 2

part = s3d.tube("Part", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, HEIGHT)
# A slit runs from the bore radially through the negative-Y side of the wall.
slit = s3d.at(s3d.box("split", SPLIT_GAP, OUTER_RADIUS * 2, HEIGHT), y=-OUTER_RADIUS, z=HEIGHT / 2)
s3d.cut(part, slit)
collar = s3d.at(s3d.tube("collar", 2 * (OUTER_RADIUS + RING_THICKNESS), 2 * OUTER_RADIUS, RING_HEIGHT), z=ring_center_z - RING_HEIGHT / 2)
s3d.join(part, collar)
s3d.hole(part, HOLE_DIA, on=s3d.ring(3, hole_circle_radius).move(z=HEIGHT))