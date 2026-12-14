import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
BLOCK_LENGTH = 60.0
FLANGE_OUTER_DIAMETER = 100.0
FLANGE_THICKNESS = 10.0
WALL_THICKNESS = 4.0
BEARING_BORE_DIAMETER = 30.0
TAPPED_HOLE_DIAMETER = 6.0
HOLE_SETBACK = 8.0
CHAMFER_SIZE = 1.0
body = s3d.cylinder("shell", OUTER_DIAMETER, BLOCK_LENGTH)
flange = s3d.at(s3d.cylinder("flange", FLANGE_OUTER_DIAMETER, FLANGE_THICKNESS), z=BLOCK_LENGTH)
s3d.join(body, flange)
s3d.hole(body, BEARING_BORE_DIAMETER, depth=BLOCK_LENGTH + FLANGE_THICKNESS)
inner_body = s3d.at(s3d.cylinder("body cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, BLOCK_LENGTH - WALL_THICKNESS), z=WALL_THICKNESS)
inner_flange = s3d.at(s3d.cylinder("flange cavity", FLANGE_OUTER_DIAMETER - 2 * WALL_THICKNESS, FLANGE_THICKNESS - WALL_THICKNESS), z=BLOCK_LENGTH)
s3d.join(inner_body, inner_flange)
s3d.cut(body, inner_body)
s3d.hole(body, TAPPED_HOLE_DIAMETER, on=s3d.ring(4, FLANGE_OUTER_DIAMETER / 2 - HOLE_SETBACK), depth=BLOCK_LENGTH + FLANGE_THICKNESS)
s3d.chamfer(body, CHAMFER_SIZE, angle=25)
s3d.at(body, z=0)