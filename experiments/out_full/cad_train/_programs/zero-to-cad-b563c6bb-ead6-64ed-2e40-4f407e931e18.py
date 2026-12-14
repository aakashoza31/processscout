import sand3d as s3d

NUM_TEETH = 200
PITCH = 0.5
LENGTH = NUM_TEETH * PITCH
TOOTH_HEIGHT = 10.0
BASE_HEIGHT = 10.0
BODY_THICKNESS = 15.0
CHAMFER_DIST = 0.2
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 20.0
POCKET_DEPTH = 5.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 8.0

body = s3d.at(s3d.box("Body", LENGTH, BASE_HEIGHT, BODY_THICKNESS), y=-BASE_HEIGHT / 2)
tooth = s3d.extrude("Tooth", s3d.poly([(-PITCH / 2, 0), (PITCH / 2, 0), (0, TOOTH_HEIGHT)]), BODY_THICKNESS)
teeth = s3d.at(tooth, on=s3d.grid(NUM_TEETH, 1, PITCH).move(y=0))
s3d.join(body, teeth)
s3d.chamfer(body, CHAMFER_DIST, edges="top")
s3d.hole(body, HOLE_DIAMETER, on=[(-LENGTH / 2 + HOLE_OFFSET, -BASE_HEIGHT), (LENGTH / 2 - HOLE_OFFSET, -BASE_HEIGHT)])
pocket = s3d.box("Pocket", POCKET_WIDTH, POCKET_DEPTH, POCKET_HEIGHT)
pocket = s3d.at(pocket, x=LENGTH / 2, y=POCKET_DEPTH / 2 - BASE_HEIGHT, z=(BODY_THICKNESS - POCKET_HEIGHT) / 2)
s3d.cut(body, pocket)