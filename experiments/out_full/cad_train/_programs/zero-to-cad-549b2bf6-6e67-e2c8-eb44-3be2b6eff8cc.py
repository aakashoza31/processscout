import sand3d as s3d

OUTER_DIAMETER = 80
CAP_HEIGHT = 30
WALL_THICKNESS = 5
TAB_WIDTH = 20
TAB_HEIGHT = 10
TAB_DEPTH = 8
HOLE_DIAMETER = 10
HOLE_DEPTH = 12
CHAMFER_DISTANCE = 2

cap = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, CAP_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(cap, cavity)
s3d.chamfer(cap, CHAMFER_DISTANCE)

pockets = s3d.at(s3d.box("Pocket", TAB_WIDTH, TAB_HEIGHT, TAB_DEPTH + WALL_THICKNESS), on=s3d.grid(2, 1, TAB_WIDTH + 10), z=CAP_HEIGHT - TAB_DEPTH)
s3d.cut(cap, pockets)
bottom_cut = s3d.box("Bottom recess", TAB_WIDTH / 2, CAP_HEIGHT / 2, WALL_THICKNESS / 2)
s3d.cut(cap, bottom_cut)
side_frame = s3d.Frame((OUTER_DIAMETER / 2 - WALL_THICKNESS / 2, -HOLE_DEPTH, CAP_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1))
s3d.hole(cap, HOLE_DIAMETER, depth=HOLE_DEPTH, on=side_frame)