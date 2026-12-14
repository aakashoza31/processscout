import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
BASE_POCKET_LENGTH = 60.0
BASE_POCKET_WIDTH = 60.0
RIM_OUTER_DIA = 90.0
RIM_INNER_DIA = 70.0
RIM_HEIGHT = 4.0
RIB_WIDTH = 8.0
HOLE_DIAMETER = 3.0
NUM_HOLES = 10
CHAMFER_DISTANCE = 1.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_DISTANCE), BASE_THICKNESS)
s3d.pocket(base, s3d.rect(BASE_POCKET_LENGTH, BASE_POCKET_WIDTH), depth=BASE_THICKNESS)
rim = s3d.tube("rim", RIM_OUTER_DIA, RIM_INNER_DIA, RIM_HEIGHT)
s3d.join(base, rim)
horizontal_rib = s3d.box("horizontal rib", BASE_LENGTH, RIB_WIDTH, RIM_HEIGHT)
vertical_rib = s3d.box("vertical rib", RIB_WIDTH, BASE_WIDTH, RIM_HEIGHT)
s3d.join(base, horizontal_rib, vertical_rib)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(NUM_HOLES, (RIM_INNER_DIA / 2 + RIM_OUTER_DIA / 2) / 2))