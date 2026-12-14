import sand3d as s3d

HALF_INNER = 25.4
HALF_OUTER = 31.75
CORNER_RADIUS = HALF_OUTER - HALF_INNER
LENGTH = 330.2
HOLE_POSITION = -80.72
HOLE_DIAMETER = 16.67

bar = s3d.extrude("rounded_bar", s3d.rect(2 * HALF_OUTER, 2 * HALF_OUTER, r=CORNER_RADIUS), LENGTH)
bar = s3d.at(bar, rx=90, y=LENGTH / 2, z=HALF_OUTER)
s3d.hole(bar, HOLE_DIAMETER, on=s3d.Frame((0, HOLE_POSITION + LENGTH / 2, HALF_OUTER), normal=(1, 0, 0)))