import sand3d as s3d
OUTER_DIA = 80.0
HOUSING_LEN = 60.0
FLANGE_H = 12.0
FLANGE_DIA = 100.0
WALL_THK = 4.0
SHAFT_DIA = 30.0
CAV_W = 20.0
CAV_D = 22.0
CAV_H = 3.0
FILLET_R = 1.5
MOUNT_DIA = 5.0
MOUNT_SPACING = 48.0
RIB_W = 10.0
RIB_T = 3.0
RIB_L = 24.0

housing = s3d.at(s3d.cylinder("housing", OUTER_DIA, HOUSING_LEN), y=-23.0)
flange = s3d.at(s3d.cylinder("flange", FLANGE_DIA, FLANGE_H), y=13.0)
s3d.join(housing, flange)
s3d.cut(housing, s3d.at(s3d.cylinder("interior", OUTER_DIA - 2 * WALL_THK, HOUSING_LEN - 2 * WALL_THK), y=-23.0, z=WALL_THK))
s3d.hole(housing, SHAFT_DIA, on=s3d.Frame((0, -23.0, 0)))
s3d.cut(housing, s3d.at(s3d.extrude("cavity", s3d.rect(CAV_W, CAV_D, r=FILLET_R), CAV_H + WALL_THK), x=SHAFT_DIA / 2 + 3.0, y=-23.0, z=HOUSING_LEN - CAV_H))
s3d.hole(housing, MOUNT_DIA, on=s3d.grid(2, 1, MOUNT_SPACING).move(y=-23.0))
rib_y = -23.0 - HOUSING_LEN / 4
rib_a = s3d.at(s3d.box("rib_a", RIB_W, RIB_T, RIB_L), y=rib_y, z=HOUSING_LEN)
rib_b = s3d.at(s3d.box("rib_b", RIB_T, RIB_W, RIB_L), y=rib_y, z=HOUSING_LEN)
s3d.join(housing, rib_a, rib_b)