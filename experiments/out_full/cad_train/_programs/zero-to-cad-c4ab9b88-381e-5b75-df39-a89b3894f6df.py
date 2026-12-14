import sand3d as s3d

BASE_WIDTH = 60.0
BASE_HEIGHT = 20.0
BASE_THICKNESS = 3.0
OVAL_WIDTH = 30.0
OVAL_HEIGHT = 15.0
OVAL_EXTRUDE = 8.0
POCKET_WIDTH = 12.0
POCKET_HEIGHT = 6.0
POCKET_DEPTH = 3.0
HOLE_DIAMETER = 5.0
FILLET_RADIUS = 1.0
CHAMFER_DIST = 0.5

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_HEIGHT, r=FILLET_RADIUS), BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, edges="bottom")
oval_center_y = BASE_HEIGHT / 2 - OVAL_HEIGHT / 2
oval = s3d.at(s3d.extrude("oval", s3d.ellipse(OVAL_WIDTH, OVAL_HEIGHT), OVAL_EXTRUDE), y=oval_center_y, z=BASE_THICKNESS)
s3d.join(base, oval)
pocket_center_z = BASE_THICKNESS + OVAL_EXTRUDE / 2 - OVAL_WIDTH / 4
pocket = s3d.at(s3d.box("pocket", POCKET_DEPTH, POCKET_HEIGHT, POCKET_WIDTH), x=-POCKET_DEPTH / 2, y=BASE_HEIGHT / 2, z=pocket_center_z)
s3d.cut(base, pocket)
hole_depth = OVAL_EXTRUDE - 1.0
s3d.hole(base, HOLE_DIAMETER, depth=hole_depth, on=(0, oval_center_y, BASE_THICKNESS + OVAL_EXTRUDE))