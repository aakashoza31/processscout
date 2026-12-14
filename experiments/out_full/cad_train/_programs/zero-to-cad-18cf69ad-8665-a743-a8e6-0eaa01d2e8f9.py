import sand3d as s3d
import math

OUTER_DIAMETER_BOTTOM = 80.0
OUTER_DIAMETER_TOP = 40.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 12.0
VENT_DIAMETER = 10.0
VENT_ANGLE = 45.0
CHAMFER_DISTANCE = 1.0

TAPER_ANGLE = math.degrees(math.atan((OUTER_DIAMETER_BOTTOM - OUTER_DIAMETER_TOP) / (2 * CAP_HEIGHT)))
outer = s3d.extrude("Outer shell", s3d.circle(OUTER_DIAMETER_BOTTOM), CAP_HEIGHT, taper=TAPER_ANGLE)
cavity = s3d.extrude("Cavity", s3d.circle(OUTER_DIAMETER_BOTTOM - 2 * WALL_THICKNESS), CAP_HEIGHT, taper=TAPER_ANGLE)
s3d.cut(outer, cavity)
vent = s3d.cylinder("Vent cutter", VENT_DIAMETER, OUTER_DIAMETER_BOTTOM)
vent = s3d.at(vent, z=CAP_HEIGHT / 2, ry=90, rz=VENT_ANGLE)
s3d.cut(outer, vent)
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=30)