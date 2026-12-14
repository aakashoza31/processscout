import sand3d as s3d
import math
OUTER_RADIUS = 101.6
HOLE_RADIUS = 6.35
BAR_INNER_RADIUS = 92.95
BAR_OUTER_RADIUS = 109.23
BAR_WIDTH = 0.635
BAR_COUNT = 30
OFFSET = 25.4
THICKNESS = 1.27
plate = s3d.cylinder("plate", OUTER_RADIUS * 2, THICKNESS)
bar = s3d.box("radial bar", BAR_OUTER_RADIUS - BAR_INNER_RADIUS, BAR_WIDTH, THICKNESS)
bars = s3d.at(bar, x=(BAR_INNER_RADIUS + BAR_OUTER_RADIUS) / 2, on=s3d.ring(BAR_COUNT, 0, start=90))
s3d.join(plate, bars)
s3d.hole(plate, HOLE_RADIUS * 2)