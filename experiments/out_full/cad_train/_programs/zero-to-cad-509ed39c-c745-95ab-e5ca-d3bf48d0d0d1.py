import sand3d as s3d

LENGTH = 80.0
WIDTH = 20.0
BASE_THICKNESS = 3.0
FOLD_THICKNESS = 5.0
FOLD_HEIGHT = 8.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 12.0
HOLE_OFFSET = 10.0
CHAMFER = 0.5
OVERLAP = 0.2

fold_y = WIDTH / 2 + FOLD_THICKNESS / 2 - OVERLAP
bbox_y = (fold_y + FOLD_THICKNESS / 2 - WIDTH / 2) / 2
base = s3d.at(s3d.extrude("base", s3d.rect(LENGTH, WIDTH, chamfer=CHAMFER), BASE_THICKNESS), y=-bbox_y)
fold = s3d.at(s3d.extrude("fold", s3d.rect(LENGTH, FOLD_THICKNESS, chamfer=CHAMFER), FOLD_HEIGHT), y=fold_y-bbox_y, z=BASE_THICKNESS)
s3d.join(base, fold)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(6, 1, HOLE_SPACING).move(x=HOLE_OFFSET - LENGTH / 2 + HOLE_SPACING * 2.5, y=fold_y-bbox_y))