import sand3d as s3d
OUTER_RADIUS = 40.0
INNER_RADIUS = 15.0
HOLE_RADIUS = 7.0
THICKNESS = 10.0
GROOVE_DEPTH = 4.0
GROOVE_WIDTH = 2.0
FILLET_RADIUS = 1.0

pulley = s3d.extrude("Pulley", s3d.circle(2 * OUTER_RADIUS), THICKNESS)
s3d.hole(pulley, 2 * INNER_RADIUS)
notch = s3d.box("notch", 2 * OUTER_RADIUS, GROOVE_WIDTH, THICKNESS + 2.0)
notch = s3d.at(notch, x=OUTER_RADIUS, y=OUTER_RADIUS - GROOVE_DEPTH / 2, z=-1.0)
s3d.cut(pulley, notch)
s3d.fillet(pulley, FILLET_RADIUS, edges="top")