import sand3d as s3d

HALF_SIDE = 63.5
SIDE = 2 * HALF_SIDE
CHAMFER_WIDTH = 6.35
EXTRUDE_DEPTH = 25.4
VERTICAL_HEIGHT = EXTRUDE_DEPTH - CHAMFER_WIDTH
INNER_HALF_SIDE = HALF_SIDE - CHAMFER_WIDTH

lower = s3d.extrude("Chamfered square", s3d.rect(SIDE, SIDE), VERTICAL_HEIGHT)
upper = s3d.extrude("upper bevel", s3d.rect(SIDE, SIDE), CHAMFER_WIDTH, taper=45, on=lower.face("top"))
s3d.join(lower, upper)