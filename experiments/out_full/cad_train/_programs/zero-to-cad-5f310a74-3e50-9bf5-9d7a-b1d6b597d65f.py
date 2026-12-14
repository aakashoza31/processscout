import sand3d as s3d

BASE_LENGTH = 70.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 6.0
RIB_THICK = 4.0
RIB_HEIGHT = 12.0
RIB_EXTENSION = 8.0
RIB_COUNT = 3
RIB_SPACING = 12.0
RIB_CHAMFER = 0.5
PILOT_HOLE_DIA = 4.0
PILOT_HOLE_OFFSET_X = 15.0
PILOT_HOLE_OFFSET_Y = 0.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=RIB_CHAMFER), BASE_THICKNESS)
upright = s3d.extrude("rib upright", s3d.rect(RIB_THICK, RIB_HEIGHT, chamfer=RIB_CHAMFER), RIB_THICK)
arm = s3d.extrude("rib arm", s3d.rect(RIB_EXTENSION, RIB_THICK, chamfer=RIB_CHAMFER), RIB_THICK)
arm = s3d.at(arm, x=RIB_THICK / 2 + RIB_EXTENSION / 2)
s3d.join(upright, arm)
ribs = s3d.at(s3d.copy(upright), on=s3d.grid(1, RIB_COUNT, 0, RIB_SPACING), z=BASE_THICKNESS - RIB_THICK / 2)
s3d.join(base, ribs)
s3d.hole(base, PILOT_HOLE_DIA, on=(PILOT_HOLE_OFFSET_X, PILOT_HOLE_OFFSET_Y))