import sand3d as s3d
BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_HEIGHT = 8.0
FRAME_THICKNESS = 4.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = BASE_THICKNESS + FRAME_HEIGHT - 1.0
CHAMFER_SIZE = 0.7

bevel = s3d.extrude("bottom_bevel", s3d.rect(BASE_LENGTH - 2 * CHAMFER_SIZE, BASE_WIDTH - 2 * CHAMFER_SIZE), CHAMFER_SIZE, taper=-45)
base = s3d.at(s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS - CHAMFER_SIZE), z=CHAMFER_SIZE)
s3d.join(bevel, base)
outer = s3d.extrude("outer_frame", s3d.rect(BASE_LENGTH, BASE_WIDTH), FRAME_HEIGHT, taper=5, on=bevel.face("top"))
inner_tool = s3d.extrude("cavity", s3d.rect(BASE_LENGTH - 2 * FRAME_THICKNESS, BASE_WIDTH - 2 * FRAME_THICKNESS), FRAME_HEIGHT, on=bevel.face("top"))
s3d.cut(outer, inner_tool)
s3d.join(bevel, outer)
holes = s3d.grid(3, 2, BASE_LENGTH / 2 - FRAME_THICKNESS - 10, BASE_WIDTH - 2 * (FRAME_THICKNESS + 10))
s3d.hole(bevel, HOLE_DIAMETER, depth=HOLE_DEPTH, on=holes)