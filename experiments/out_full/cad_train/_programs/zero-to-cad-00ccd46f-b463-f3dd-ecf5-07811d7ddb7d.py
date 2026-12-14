import sand3d as s3d
import math

CHUTE_LENGTH = 70.0
CHUTE_RADIUS_OUTER = 25.0
WALL_THICKNESS = 2.0
SLOPE_ANGLE_DEG = 10.0
FITTING_DIAMETER = 12.0
FITTING_LENGTH = 20.0
CHAMFER_SIZE = 0.5
FLANGE_EXTRA = 5.0
FLANGE_THICKNESS = 2.0

floor_offset = CHUTE_LENGTH * math.tan(math.radians(SLOPE_ANGLE_DEG))
inner_radius_top = CHUTE_RADIUS_OUTER - WALL_THICKNESS
inner_radius_bottom = min(inner_radius_top + floor_offset, CHUTE_RADIUS_OUTER - WALL_THICKNESS / 2)
flange_radius = CHUTE_RADIUS_OUTER + FLANGE_EXTRA
cutter_extra_depth = CHUTE_LENGTH + FITTING_LENGTH
chute = s3d.revolve("Chute", [(CHUTE_RADIUS_OUTER, 0), (CHUTE_RADIUS_OUTER, CHUTE_LENGTH), (inner_radius_top, CHUTE_LENGTH), (inner_radius_bottom, 0)])
chute = s3d.transform(chute, rx=-90, y=-20, z=CHUTE_RADIUS_OUTER)
flange = s3d.at(s3d.cylinder("Flange", flange_radius * 2, FLANGE_THICKNESS), y=-20, z=CHUTE_RADIUS_OUTER)
s3d.join(chute, flange)
s3d.hole(chute, FITTING_DIAMETER, depth=cutter_extra_depth, on=(0, -20))
s3d.chamfer(chute, CHAMFER_SIZE, angle=30)