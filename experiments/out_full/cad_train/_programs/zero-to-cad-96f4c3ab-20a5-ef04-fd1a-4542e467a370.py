import sand3d as s3d

OUTER_DIA = 80
THICKNESS = 10
BORE_DIA = 30
POCKET_WIDTH = 40
POCKET_LENGTH = 60
POCKET_DEPTH = 6
CLEARANCE_HOLE_DIA = 10
HOLE_RADIUS = OUTER_DIA / 2 - 12
CHAMFER_LEN = 1

part = s3d.cylinder("Part", OUTER_DIA, THICKNESS)
s3d.hole(part, BORE_DIA)
pocket = s3d.extrude("Pocket", s3d.rect(POCKET_WIDTH, POCKET_LENGTH), POCKET_DEPTH)
pocket = s3d.at(pocket, z=THICKNESS - POCKET_DEPTH)
s3d.cut(part, pocket)
s3d.hole(part, CLEARANCE_HOLE_DIA, on=s3d.ring(4, HOLE_RADIUS))
s3d.chamfer(part, CHAMFER_LEN, edges="Pocket.side")