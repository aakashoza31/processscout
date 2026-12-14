import sand3d as s3d

COLUMN_WIDTH = 60.0
COLUMN_DEPTH = 60.0
COLUMN_HEIGHT = 100.0
WALL_THICKNESS = 1.5
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 30.0
POCKET_DEPTH = 20.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 12.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5

column = s3d.extrude("SquareColumn", s3d.rect(COLUMN_WIDTH, COLUMN_DEPTH, r=FILLET_RADIUS), COLUMN_HEIGHT)
inner = s3d.at(s3d.box("Interior", COLUMN_WIDTH - 2 * WALL_THICKNESS, COLUMN_DEPTH - 2 * WALL_THICKNESS, COLUMN_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(column, inner)
s3d.pocket(column, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=column.face("top"))
hole_frames = [s3d.Frame((0, -HOLE_OFFSET, COLUMN_HEIGHT / 2 - HOLE_OFFSET), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, -HOLE_OFFSET, COLUMN_HEIGHT / 2 + HOLE_OFFSET), normal=(1, 0, 0), up=(0, 0, 1))]
s3d.hole(column, HOLE_DIAMETER, on=hole_frames)
s3d.chamfer(column, CHAMFER_DISTANCE, angle=30)