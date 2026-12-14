import sand3d as s3d

END_OFFSET = 69.85
OUTER_RADIUS = 6.35
HOLE_RADIUS = 3.175
BAR_WIDTH = 6.35
DEPTH = 5.842

plate = s3d.extrude("plate", s3d.circle(2 * OUTER_RADIUS), DEPTH)
ends = s3d.at(s3d.extrude("end", s3d.circle(2 * OUTER_RADIUS), DEPTH), on=s3d.ring(2, END_OFFSET))
plate = s3d.join(plate, ends)
bar = s3d.box("connecting bar", 2 * END_OFFSET, BAR_WIDTH, DEPTH)
plate = s3d.join(plate, bar)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(3, 1, END_OFFSET))