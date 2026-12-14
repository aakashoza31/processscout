import sand3d as s3d

MAIN_DIAMETER = 30
MAIN_LENGTH = 80
BRANCH_LENGTH = 40
WALL_THICKNESS = 4
DRAIN_POCKET_WIDTH = 20
DRAIN_POCKET_HEIGHT = 12
DRAIN_POCKET_DEPTH = 6
DRAIN_HOLE_DIAMETER = 3
DRAIN_HOLE_SPACING = 10
DRAIN_HOLE_ROWS = 2
DRAIN_HOLE_COLS = 5
CHAMFER_DISTANCE = 2

outer = s3d.extrude("Drain body", s3d.poly([(-15, -40), (15, -40), (15, 10), (20, 10), (20, 40), (-20, 40), (-20, 10), (-15, 10)], chamfer=CHAMFER_DISTANCE), WALL_THICKNESS)
inner = s3d.extrude("Interior", s3d.poly([(-11, -36), (11, -36), (11, 21), (16, 21), (16, 32), (-16, 32), (-16, 21), (-11, 21)]), WALL_THICKNESS + 0.01)
s3d.cut(outer, inner)
pocket = s3d.at(s3d.box("Drain pocket cutter", DRAIN_POCKET_DEPTH, DRAIN_POCKET_WIDTH, DRAIN_POCKET_HEIGHT), x=17, y=25, z=2)
s3d.cut(outer, pocket)