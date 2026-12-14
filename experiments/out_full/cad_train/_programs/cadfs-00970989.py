import sand3d as s3d

MAJOR_RADIUS = 11.5
MINOR_RADIUS = 7.5
OUTER_FILLET = 0.75
THICKNESS = 2.9
HOLE_RADIUS = 5.3
HOLE_DEPTH = 2.0

washer = s3d.extrude("elliptical_washer", s3d.ellipse(2 * MAJOR_RADIUS, 2 * MINOR_RADIUS), THICKNESS)
s3d.hole(washer, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=washer.face("top"))
s3d.fillet(washer, OUTER_FILLET, edges="top")
s3d.fillet(washer, OUTER_FILLET, edges="bottom")