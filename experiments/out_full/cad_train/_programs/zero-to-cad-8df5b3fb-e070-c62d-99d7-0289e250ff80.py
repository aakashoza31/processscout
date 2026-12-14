import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 40.0
FRAME_HEIGHT = 6.0
FRAME_THICKNESS = 4.0
RIB_HEIGHT = 3.0
HOLE_DIAMETER = 3.0
HOLE_GRID_ROWS = 3
HOLE_GRID_COLS = 4
HOLE_GRID_SPACING_X = 12.0
HOLE_GRID_SPACING_Y = 10.0
CHAMFER_DISTANCE = 1.0

inner_width = OUTER_WIDTH - 2 * FRAME_THICKNESS
inner_depth = OUTER_DEPTH - 2 * FRAME_THICKNESS
frame = s3d.extrude("frame", s3d.rect(OUTER_WIDTH, OUTER_DEPTH), FRAME_HEIGHT)
inner = s3d.at(s3d.extrude("opening tool", s3d.rect(inner_width, inner_depth), FRAME_HEIGHT + 2), z=-1)
s3d.cut(frame, inner)
rib = s3d.extrude("corner rib", s3d.rect(FRAME_THICKNESS, FRAME_THICKNESS), RIB_HEIGHT)
rib = s3d.at(rib, z=FRAME_HEIGHT)
ribs = s3d.at(rib, on=[s3d.Frame((-inner_width / 2, -inner_depth / 2, 0)), s3d.Frame((inner_width / 2, -inner_depth / 2, 0)), s3d.Frame((inner_width / 2, inner_depth / 2, 0)), s3d.Frame((-inner_width / 2, inner_depth / 2, 0))], rz=45)
s3d.join(frame, ribs)
s3d.chamfer(frame, CHAMFER_DISTANCE, edges="side")