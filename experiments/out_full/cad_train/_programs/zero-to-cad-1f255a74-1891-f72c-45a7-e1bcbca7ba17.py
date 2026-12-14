import sand3d as s3d

OUTER_DIA = 80.0
INNER_DIA = 30.0
BASE_THK = 8.0
DOME_RAD = 12.0
DOME_HT = 6.0
CHAMFER_LEN = 0.5
GROOVE_WIDTH = 3.0
GROOVE_DEPTH = 2.0
HOLE_DIA = 5.0
HOLE_OFFSET = INNER_DIA / 2.0 - 5.0

base = s3d.extrude("Base", s3d.circle(OUTER_DIA), BASE_THK)
s3d.chamfer(base, CHAMFER_LEN, edges="bottom")
dome = s3d.at(s3d.cylinder("Dome", DOME_RAD * 2, DOME_HT), z=BASE_THK)
base = s3d.join(base, dome)
s3d.hole(base, HOLE_DIA, on=s3d.ring(4, HOLE_OFFSET))