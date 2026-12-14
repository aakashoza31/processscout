import sand3d as s3d

BODY_RADIUS = 68
BODY_LENGTH = 100
CROSS_HOLE_RADIUS = 2.5
CROSS_HOLE_OFFSET = 20.5
CROSS_HOLE_LENGTH = 150
LARGE_PEG_RADIUS = 8.5
LARGE_PEG_LENGTH = 9
PEG_RADIUS = 7
PEG_LENGTH = 18

body = s3d.at(s3d.cylinder("body", BODY_RADIUS * 2, BODY_LENGTH), x=-BODY_LENGTH / 2, y=0, z=BODY_RADIUS, ry=90)
s3d.hole(body, CROSS_HOLE_RADIUS * 2, on=s3d.Frame((-BODY_LENGTH / 2, -CROSS_HOLE_OFFSET, BODY_RADIUS), normal=(0, 0, 1)))
s3d.hole(body, CROSS_HOLE_RADIUS * 2, on=s3d.Frame((-BODY_LENGTH / 2, BODY_RADIUS, BODY_RADIUS - CROSS_HOLE_OFFSET), normal=(0, 1, 0)))
large_peg = s3d.at(s3d.cylinder("large peg", LARGE_PEG_RADIUS * 2, LARGE_PEG_LENGTH), x=BODY_LENGTH / 2, z=BODY_RADIUS, ry=90)
small_peg = s3d.at(s3d.cylinder("peg tip", PEG_RADIUS * 2, PEG_LENGTH), x=BODY_LENGTH / 2 + LARGE_PEG_LENGTH, z=BODY_RADIUS, ry=90)
s3d.join(body, large_peg, small_peg)
