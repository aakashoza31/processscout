import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 50.0
BASE_THICKNESS = 8.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 10.0
RIB_LENGTH = BASE_DEPTH - 10.0
RIB_OFFSET_Y1 = -BASE_WIDTH / 2 + 15.0
RIB_OFFSET_Y2 = BASE_WIDTH / 2 - 15.0

base = s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
base = s3d.at(base, x=-RIB_LENGTH / 2, z=5.0)
rib1 = s3d.box("rib", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT)
rib1 = s3d.at(rib1, x=BASE_WIDTH / 2 - 0.01, y=RIB_OFFSET_Y1, z=5.0)
rib2 = s3d.box("rib", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT)
rib2 = s3d.at(rib2, x=BASE_WIDTH / 2 - 0.01, y=RIB_OFFSET_Y2, z=5.0)
s3d.join(base, rib1, rib2)