import sand3d as s3d

OUTER_MAJOR = 60.0
OUTER_MINOR = 40.0
INNER_MAJOR = 30.0
INNER_MINOR = 20.0
THICKNESS = 5.0
DOME_RADIUS = 8.0
DOME_HEIGHT = 4.0
COUNTERSINK_DIAMETER = 4.0
COUNTERSINK_TOP_DIAMETER = 8.0
COUNTERSINK_DEPTH = 3.0
NOTCH_WIDTH = 10.0
NOTCH_HEIGHT = 5.0
NOTCH_OFFSET = 20.0
CHAMFER_DISTANCE = 0.7
DOME_FILLET = 1.0

base = s3d.extrude("base", s3d.ellipse(OUTER_MAJOR * 2, OUTER_MINOR * 2), THICKNESS)
inner_depth = THICKNESS - (THICKNESS - DOME_HEIGHT)
s3d.pocket(base, s3d.ellipse(INNER_MAJOR * 2, INNER_MINOR * 2), depth=inner_depth, on=base.face("top"))
notch = s3d.at(s3d.box("notch", NOTCH_WIDTH, NOTCH_HEIGHT, THICKNESS), x=NOTCH_OFFSET)
s3d.cut(base, notch)
dome = s3d.at(s3d.cylinder("dome", DOME_RADIUS * 2, DOME_HEIGHT), z=THICKNESS - DOME_HEIGHT)
s3d.fillet(dome, DOME_FILLET, edges="top")
s3d.join(base, dome)
s3d.hole(base, COUNTERSINK_DIAMETER, depth=THICKNESS + DOME_HEIGHT, cbore=(COUNTERSINK_TOP_DIAMETER, COUNTERSINK_DEPTH))
s3d.chamfer(base, CHAMFER_DISTANCE, angle=30)