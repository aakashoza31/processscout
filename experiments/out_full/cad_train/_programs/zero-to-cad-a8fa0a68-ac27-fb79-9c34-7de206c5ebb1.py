import sand3d as s3d
import math
# Source dimensions expressed in millimetres after applying the source scale.
SCALE = 0.263
OUTER_DIA = 380.0 * SCALE
BORE_DIA = 335.0 * SCALE
WALL_THK = (OUTER_DIA - BORE_DIA) / 2.0
COLLAR_WIDTH = 30.0 * SCALE
PILOT_HOLE_DIA = 5.0 * SCALE
SLOT_WIDTH = 8.0 * SCALE
SLOT_LENGTH = 20.0 * SCALE
FILLET_RADIUS = 0.4 * SCALE
R_OUT = OUTER_DIA / 2
R_IN = BORE_DIA / 2
SLOT_CENTER_X = R_OUT - WALL_THK / 2
collar = s3d.extrude("Collar", s3d.circle(OUTER_DIA), COLLAR_WIDTH)
s3d.hole(collar, PILOT_HOLE_DIA)
slot = s3d.extrude("Side slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), WALL_THK * 2, on=s3d.Frame((0, SLOT_CENTER_X, 0), normal=(1, 0, 0)))
s3d.cut(collar, slot)
s3d.chamfer(collar, FILLET_RADIUS, angle=30)