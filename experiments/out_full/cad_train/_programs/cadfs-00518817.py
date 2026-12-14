import sand3d as s3d

HALF_WIDTH = 51.44
HALF_HEIGHT = 38.23
BASE_THICKNESS = 23.368
RAISED_DEPTH = 36.576
ARC_RADIUS = 26.21
HOLE_DIAMETER = 27.47

base = s3d.box("Base", 2 * HALF_WIDTH, 2 * HALF_HEIGHT, BASE_THICKNESS)
# The two measured arc centres and angles follow the source sketch's upper and lower runs.
OUTLINE_ARCS = [
    s3d.arc(center=(2.56, 0), r=26.21, start=180, end=360),
    s3d.arc(center=(2.56, 0.48), r=ARC_RADIUS, start=-1.05, end=181.05)
]
profile = s3d.poly(OUTLINE_ARCS)
raised = s3d.extrude("RaisedProfile", profile, RAISED_DEPTH)
s3d.join(base, raised)
s3d.hole(base, HOLE_DIAMETER, on=(2.56, 0.48))
