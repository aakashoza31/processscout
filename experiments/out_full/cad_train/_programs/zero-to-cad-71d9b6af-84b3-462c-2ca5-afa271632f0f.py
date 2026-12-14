import sand3d as s3d
OUTER_DIAMETER = 40
BODY_LENGTH = 80
WALL_THICKNESS = 4
OVAL_WIDTH = 30
OVAL_HEIGHT = 15
INTERIOR_FILLET = 2
BOLT_HOLE_DIAMETER = 5
BOLT_HOLE_OFFSET = 20
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_COUNT = 4
CHAMFER_DIST = 1
body = s3d.cylinder("Body", OUTER_DIAMETER, BODY_LENGTH)
ellipse_cut = s3d.extrude("Ellipse cut", s3d.ellipse(OVAL_WIDTH * 2, OVAL_HEIGHT * 2), BODY_LENGTH + 2 * WALL_THICKNESS, on=s3d.Frame((0, 0, -WALL_THICKNESS)))
s3d.cut(body, ellipse_cut)
s3d.chamfer(body, CHAMFER_DIST, edges="top", angle=60)