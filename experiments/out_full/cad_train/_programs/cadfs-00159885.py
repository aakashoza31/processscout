import sand3d as s3d

BASE_RADIUS = 35.5
BASE_THICKNESS = 4.5
EDGE_FILLET = 1.0
POST_RADIUS = 4.85
POST_BOTTOM = BASE_THICKNESS
POST_HEIGHT = 60.0
KNOB_BOTTOM_Z = 64.21
KNOB_TOP_Z = 85.08
KNOB_BOTTOM_RADIUS = 4.06
KNOB_TOP_RADIUS = 17.0
KNOB_FILLET = 3.0
HOLE_DEPTH = BASE_THICKNESS + 2.0

base = s3d.cylinder("Base", BASE_RADIUS * 2, BASE_THICKNESS)
s3d.fillet(base, EDGE_FILLET, edges="all")
for radius, diameter, count in [(7.5, 3.0, 6), (15.0, 3.66, 9), (22.5, 4.0, 16), (30.0, 4.5, 24)]:
    frames = s3d.ring(count, radius, on=s3d.Frame((0, 0, BASE_THICKNESS)))
    s3d.hole(base, diameter, depth=HOLE_DEPTH, on=frames)
post = s3d.at(s3d.cylinder("Upright", POST_RADIUS * 2, POST_HEIGHT), z=POST_BOTTOM)
s3d.join(base, post)
head = s3d.at(s3d.cone("Revolved head", KNOB_BOTTOM_RADIUS * 2, KNOB_TOP_Z - KNOB_BOTTOM_Z, d2=KNOB_TOP_RADIUS * 2), z=KNOB_BOTTOM_Z)
s3d.fillet(head, KNOB_FILLET, edges="all")
s3d.join(base, head)