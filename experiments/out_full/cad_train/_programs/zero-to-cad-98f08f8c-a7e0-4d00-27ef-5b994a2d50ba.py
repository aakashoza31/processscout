import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 30.0
BASE_THICKNESS = 5.0
WAVE_AMPLITUDE = 3.0
WAVE_COUNT = 4
RIB_HEIGHT = 3.0
RIB_WIDTH = 70.0
ARM_LENGTH = 20.0
ARM_WIDTH = 8.0
ARM_THICKNESS = 2.0
PILOT_HOLE_DIAMETER = 4.0
PILOT_HOLE_OFFSET_X = 20.0
CHAMFER_SIZE = 0.5
FILLET_RADIUS = 0.75

base = s3d.extrude("Base", s3d.poly([(-22.5, 0), (57.5, 0), (57.5, 5), (47.5, 8), (37.5, 5), (27.5, 8), (17.5, 5), (7.5, 8), (-2.5, 5), (-12.5, 8), (-22.5, 5)]), BASE_DEPTH)
base = s3d.at(base, rx=90, y=7.5, z=1)
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, BASE_DEPTH, r=FILLET_RADIUS), RIB_HEIGHT)
rib = s3d.at(rib, x=-22.5, y=7.5, z=BASE_THICKNESS - 0.01 + 1)
arm = s3d.extrude("Arm", s3d.rect(ARM_WIDTH, ARM_THICKNESS, r=FILLET_RADIUS), ARM_THICKNESS)
arm = s3d.at(arm, x=-22.5, y=17.5, z=0)
s3d.join(base, rib, arm)
s3d.hole(base, PILOT_HOLE_DIAMETER, on=s3d.Frame((-2.5, -7.5, 1)))