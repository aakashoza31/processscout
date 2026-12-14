import sand3d as s3d

OUTER_WIDTH = 95.25
OUTER_HEIGHT = 47.625
OPENING_WIDTH = 76.2
OPENING_HEIGHT = 22.225
DEPTH = 12.7
HOLE_RADIUS = 3.97

frame = s3d.box("Frame", OUTER_WIDTH, OUTER_HEIGHT, DEPTH)
s3d.cut(frame, s3d.box("Opening cutter", OPENING_WIDTH, OPENING_HEIGHT, DEPTH + 2))
s3d.hole(frame, HOLE_RADIUS * 2, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)))