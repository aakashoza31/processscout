import sand3d as s3d

LOWER_WIDTH = 31
LOWER_DEPTH = 50
UPPER_WIDTH = 51
UPPER_DEPTH = 80
LOFT_HEIGHT = 70
TOP_CHAMFER_WIDTH = 10
CORNER_CHAMFER_WIDTH = 5

lower = s3d.at(s3d.rect(LOWER_WIDTH, LOWER_DEPTH))
upper = s3d.at(s3d.rect(UPPER_WIDTH, UPPER_DEPTH), z=LOFT_HEIGHT)
part = s3d.loft("LoftedPart", lower, upper)
part = s3d.chamfer(part, TOP_CHAMFER_WIDTH, edges="end")
s3d.chamfer(part, CORNER_CHAMFER_WIDTH, edges="seam")