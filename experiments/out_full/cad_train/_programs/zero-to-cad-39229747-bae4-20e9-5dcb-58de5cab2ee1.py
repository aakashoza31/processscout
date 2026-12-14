import sand3d as s3d

OUTER_DIA = 80
PULLEY_THICK = 30
SHELL_THK = 3
V_GROOVE_DEPTH = 5
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_CNT = 4
MOUNT_HOLE_RAD = 30
CHAMFER_SZ = 1

pulley = s3d.cylinder("Pulley", OUTER_DIA, PULLEY_THICK)
groove = s3d.extrude("V groove cutter", s3d.poly([(OUTER_DIA / 2, -PULLEY_THICK / 2), (OUTER_DIA / 2 - V_GROOVE_DEPTH, 0), (OUTER_DIA / 2, PULLEY_THICK / 2)]), PULLEY_THICK / 2)
s3d.cut(pulley, groove)
s3d.hole(pulley, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_CNT, MOUNT_HOLE_RAD, angle=360))