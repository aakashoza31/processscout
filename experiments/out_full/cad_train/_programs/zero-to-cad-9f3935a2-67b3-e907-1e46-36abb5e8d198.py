import sand3d as s3d
import math

HOUSING_OD = 60.0
HOUSING_LENGTH = 70.0
STEP1_LEN = 30.0
INNER_DIA_STEP1 = 30.0
INNER_DIA_STEP2 = 20.0
SHOULDER_RADIUS = 3.0
RIB_OUTWARD = 4.0
RIB_WIDTH = 5.0
RIB_AXIAL = 30.0
RIB_COUNT = 6
CHAMFER = 1.0

housing = s3d.cylinder("housing", HOUSING_OD, HOUSING_LENGTH)
bore1 = s3d.cylinder("bore1", INNER_DIA_STEP1, STEP1_LEN)
bore2 = s3d.at(s3d.cylinder("bore2", INNER_DIA_STEP2, HOUSING_LENGTH - STEP1_LEN), z=STEP1_LEN)
bore = s3d.join(bore1, bore2)
s3d.fillet(bore, SHOULDER_RADIUS, edges="all")
s3d.cut(housing, bore)
rib = s3d.box("rib", RIB_WIDTH, RIB_AXIAL, RIB_OUTWARD)
rib = s3d.chamfer(rib, CHAMFER, edges="all")
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, HOUSING_OD / 2 + RIB_OUTWARD / 2))
s3d.join(housing, ribs)