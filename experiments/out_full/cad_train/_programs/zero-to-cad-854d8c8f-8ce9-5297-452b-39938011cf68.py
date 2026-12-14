import sand3d as s3d
import math

OUTER_RADIUS = 40.0
HEIGHT = 80.0
WALL_THICKNESS = 3.0
RIM_FILLET = 2.0
VENT_COUNT = 12
VENT_WIDTH = 6.0
VENT_DEPTH_EXTRA = 0.5

vent_depth = WALL_THICKNESS + VENT_DEPTH_EXTRA
vent_center_radius = OUTER_RADIUS - WALL_THICKNESS / 2
cutter_height = HEIGHT + vent_depth

housing = s3d.cylinder("LampHousing", 2 * OUTER_RADIUS, HEIGHT)
s3d.fillet(housing, RIM_FILLET, edges="top")
cavity = s3d.at(s3d.cylinder("Cavity", 2 * (OUTER_RADIUS - WALL_THICKNESS), HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(housing, cavity)
vent = s3d.box("VentCutter", VENT_WIDTH, vent_depth, cutter_height)
vents = s3d.at(vent, on=s3d.ring(VENT_COUNT, vent_center_radius), z=HEIGHT / 2, rz=0)
s3d.cut(housing, vents)