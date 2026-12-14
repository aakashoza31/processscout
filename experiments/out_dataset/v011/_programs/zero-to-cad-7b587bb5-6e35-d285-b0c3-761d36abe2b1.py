import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_THICKNESS = 5.0
FRAME_HEIGHT = 8.0
FRAME_THICKNESS = 5.0
CHAMFER_SIZE = 1.0
HOLE_DIA = 6.0
HOLE_GRID_SPACING = 20.0

part = s3d.extrude("part", s3d.rect(BASE_WIDTH, BASE_DEPTH), BASE_THICKNESS + FRAME_HEIGHT)
cavity = s3d.at(s3d.extrude("cavity", s3d.rect(BASE_WIDTH - 2 * FRAME_THICKNESS, BASE_DEPTH - 2 * FRAME_THICKNESS), FRAME_HEIGHT + 2 * CHAMFER_SIZE), z=BASE_THICKNESS)
s3d.cut(part, cavity)
s3d.chamfer(part, CHAMFER_SIZE, edges="side")
opening = s3d.at(s3d.box("rail opening", FRAME_THICKNESS, 2 * FRAME_THICKNESS, FRAME_HEIGHT + CHAMFER_SIZE), y=BASE_DEPTH / 2 - FRAME_THICKNESS / 2, z=BASE_THICKNESS)
s3d.cut(part, opening)
s3d.hole(part, HOLE_DIA, on=s3d.grid(3, 3, HOLE_GRID_SPACING, HOLE_GRID_SPACING).move(z=BASE_THICKNESS))