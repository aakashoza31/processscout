import sand3d as s3d

OUTER_SQUARE_SIZE = 80.0
CHANNEL_DEPTH = 20.0
WALL_THICKNESS = 2.0
NOTCH_WIDTH = 20.0
NOTCH_DEPTH = 10.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 15.0
POCKET_DEPTH = 10.0
SCREW_HOLE_DIAMETER = 4.0
SCREW_SETBACK = 2.0
CHAMFER_DISTANCE = 1.0

half = OUTER_SQUARE_SIZE / 2
outer = s3d.poly([(-half, -half), (half, -half), (half, half - NOTCH_DEPTH), (half - NOTCH_WIDTH / 2, half - NOTCH_DEPTH), (half - NOTCH_WIDTH / 2, half), (-half, half)])
body = s3d.extrude("Body", outer, CHANNEL_DEPTH)
inner_half = half - WALL_THICKNESS
inner = s3d.poly([(-inner_half, -inner_half), (inner_half, -inner_half), (inner_half, half - NOTCH_DEPTH - WALL_THICKNESS), (half - NOTCH_WIDTH / 2 - WALL_THICKNESS, half - NOTCH_DEPTH - WALL_THICKNESS), (half - NOTCH_WIDTH / 2 - WALL_THICKNESS, inner_half), (-inner_half, inner_half)])
cavity = s3d.at(s3d.extrude("Cavity", inner, CHANNEL_DEPTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
pocket = s3d.at(s3d.box("Pocket cutter", POCKET_WIDTH, POCKET_HEIGHT, POCKET_DEPTH + WALL_THICKNESS), z=CHANNEL_DEPTH - (POCKET_DEPTH + WALL_THICKNESS) / 2)
s3d.cut(body, pocket)
corner_offset = half - WALL_THICKNESS / 2 - SCREW_SETBACK
s3d.hole(body, SCREW_HOLE_DIAMETER, on=[(corner_offset, corner_offset), (-corner_offset, corner_offset), (corner_offset, -corner_offset), (-corner_offset, -corner_offset)])
s3d.chamfer(body, CHAMFER_DISTANCE, angle=1.0)
