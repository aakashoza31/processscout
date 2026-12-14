import sand3d as s3d

LENGTH_LEG1 = 80
LENGTH_LEG2 = 60
THICKNESS = 12
HEIGHT = 20
POCKET_WIDTH = 30
POCKET_HEIGHT = 10
POCKET_DEPTH = 8
POCKET_OFFSET = 5
HOLE_DIAMETER = 8
COUNTERBORE_DIAMETER = 16
COUNTERBORE_DEPTH = 4
FILLET_RADIUS = 2

horizontal_leg = s3d.box("Horizontal leg", LENGTH_LEG1, THICKNESS, HEIGHT)
vertical_leg = s3d.box("Vertical leg", THICKNESS, LENGTH_LEG2, HEIGHT)
result = s3d.join(horizontal_leg, s3d.at(vertical_leg, x=0, y=0))
pocket = s3d.box("Pocket cutter", POCKET_WIDTH, POCKET_HEIGHT, POCKET_DEPTH + THICKNESS)
pocket = s3d.at(pocket, x=THICKNESS + POCKET_OFFSET + POCKET_WIDTH / 2, y=THICKNESS / 2, z=HEIGHT - POCKET_DEPTH)
s3d.cut(result, pocket)
s3d.hole(result, COUNTERBORE_DIAMETER, on=(THICKNESS / 2, THICKNESS / 2))
