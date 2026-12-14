import sand3d as s3d

BASE_WIDTH = 20
BASE_DEPTH = 12
BASE_HEIGHT = 60
CHAMFER_SIZE = 1

base = s3d.extrude("ChamferedBox", s3d.rect(BASE_WIDTH - 2 * CHAMFER_SIZE, BASE_DEPTH - 2 * CHAMFER_SIZE), CHAMFER_SIZE, taper=-45)
upper = s3d.at(s3d.box("Upper", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT - CHAMFER_SIZE), z=CHAMFER_SIZE)
s3d.join(base, upper)