import sand3d as s3d

HALF_WIDTH = 76.2
BLOCK_DEPTH = 101.6
BORE_RADIUS = 38.1
FLANGE_RADIUS = 57.15
FLANGE_THICKNESS = 9.525

part = s3d.at(s3d.box("Block", 2 * HALF_WIDTH, 2 * HALF_WIDTH, BLOCK_DEPTH), z=FLANGE_THICKNESS)
s3d.hole(part, 2 * BORE_RADIUS)
flange = s3d.extrude("Flange", s3d.circle(2 * FLANGE_RADIUS), FLANGE_THICKNESS)
s3d.hole(flange, 2 * BORE_RADIUS)
part = s3d.join(part, s3d.at(s3d.copy(flange), z=0))
upper = s3d.at(flange, z=BLOCK_DEPTH + FLANGE_THICKNESS)