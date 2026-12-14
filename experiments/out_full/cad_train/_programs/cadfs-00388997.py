import sand3d as s3d

BAR_LENGTH = 200
OUTER_RADIUS = 4
HOLE_RADIUS = 2
THICKNESS = 4
OFFSET_DISTANCE = 25

bar = s3d.extrude("bar", s3d.slot(BAR_LENGTH + 2 * OUTER_RADIUS, 2 * OUTER_RADIUS), THICKNESS)
s3d.hole(bar, 2 * HOLE_RADIUS, on=s3d.grid(3, 1, BAR_LENGTH / 2))
s3d.at(bar, x=0, y=0, z=OFFSET_DISTANCE)
