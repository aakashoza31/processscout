import sand3d as s3d
import math

MAJOR_DIA = 80.0
WALL_THK = 5.0
HOUSING_LEN = 60.0
TAPER_DEG = 10.0
VENT_WIDTH = 6.0
VENT_DEPTH = 2.0
CHAMFER = 2.0
FILLET = 1.0
LIP_THICKNESS = 3.0
LIP_HEIGHT = 2.0

outer_radius = MAJOR_DIA / 2
inner_radius_bottom = outer_radius - WALL_THK
inner_radius_top = inner_radius_bottom - HOUSING_LEN * math.tan(math.radians(TAPER_DEG))
if inner_radius_top < 0:
    inner_radius_top = 0.5
vent_bottom_z = HOUSING_LEN / 2 - VENT_WIDTH / 2
vent_top_z = HOUSING_LEN / 2 + VENT_WIDTH / 2
vent_radius = outer_radius - WALL_THK / 2
lip_bottom_z = HOUSING_LEN - LIP_HEIGHT
housing = s3d.revolve("housing", [
    (outer_radius - FILLET, 0),
    (outer_radius, FILLET),
    (outer_radius, vent_bottom_z),
    (vent_radius, vent_bottom_z),
    (vent_radius, vent_top_z),
    (outer_radius, vent_top_z),
    (outer_radius, lip_bottom_z),
    (outer_radius + LIP_THICKNESS, lip_bottom_z),
    (outer_radius + LIP_THICKNESS, HOUSING_LEN),
    (inner_radius_top, HOUSING_LEN),
    (inner_radius_bottom - FILLET, FILLET),
    (inner_radius_bottom, 0),
])