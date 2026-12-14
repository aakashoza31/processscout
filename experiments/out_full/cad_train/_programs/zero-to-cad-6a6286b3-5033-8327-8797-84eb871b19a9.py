import sand3d as s3d

LEG_LENGTH = 80
LEG_WIDTH = 30
THICKNESS = 12
RELIEF_RADIUS = 6
CHAMFER_SIZE = 1
HOLE_DIAMETER = 5
HOLE_DEPTH = THICKNESS - 3
HOLE_SPACING = 20
HOLES_PER_LEG = 3
POCKET_WIDTH = 12
POCKET_DEPTH = 20
POCKET_EXTRA_DEPTH = THICKNESS - 2
COUNTERBORE_DIAMETER = 8
COUNTERBORE_DEPTH = THICKNESS - 4

plate = s3d.extrude("cross bracket", s3d.rect(LEG_LENGTH, LEG_WIDTH), THICKNESS)
vertical = s3d.extrude("vertical leg", s3d.rect(LEG_WIDTH, LEG_LENGTH), THICKNESS)
s3d.join(plate, vertical)
relief_cylinder = s3d.at(s3d.cylinder("relief cutter", 2 * RELIEF_RADIUS, THICKNESS), x=LEG_WIDTH / 2, y=LEG_WIDTH / 2)
relief_clip = s3d.at(s3d.box("relief clip", LEG_WIDTH, LEG_WIDTH, THICKNESS), x=LEG_WIDTH / 2, y=LEG_WIDTH / 2)
s3d.cut(plate, s3d.intersect(relief_cylinder, relief_clip))
s3d.chamfer(plate, CHAMFER_SIZE, edges="top bottom")
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLES_PER_LEG, 1, HOLE_SPACING, on=s3d.Frame((LEG_WIDTH + HOLE_SPACING / 2, LEG_WIDTH / 2, THICKNESS))))
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLES_PER_LEG, 1, HOLE_SPACING, on=s3d.Frame((LEG_WIDTH / 2, LEG_WIDTH + HOLE_SPACING / 2, THICKNESS))))