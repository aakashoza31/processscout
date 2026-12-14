import sand3d as s3d
import math

OUTER_RADIUS = 30.0
CHANNEL_HEIGHT = 60.0
CURVE_RADIUS = 10.0
WALL_THICKNESS = 2.0
HOLE_DIAMETER = 5.0
CHAMFER_DISTANCE = 0.5

outer = s3d.revolve("Channel", [(0, 0), (OUTER_RADIUS, 0), (OUTER_RADIUS, CHANNEL_HEIGHT - CURVE_RADIUS), (OUTER_RADIUS - CURVE_RADIUS + CURVE_RADIUS * math.cos(math.radians(45)), CHANNEL_HEIGHT - CURVE_RADIUS + CURVE_RADIUS * math.sin(math.radians(45))), (OUTER_RADIUS - CURVE_RADIUS, CHANNEL_HEIGHT), (0, CHANNEL_HEIGHT)])
inner_radius = OUTER_RADIUS - WALL_THICKNESS
inner_curve_radius = CURVE_RADIUS - WALL_THICKNESS
cavity = s3d.revolve("Cavity", [(0, WALL_THICKNESS), (inner_radius, WALL_THICKNESS), (inner_radius, CHANNEL_HEIGHT - CURVE_RADIUS), (OUTER_RADIUS - CURVE_RADIUS + inner_curve_radius * math.cos(math.radians(45)), CHANNEL_HEIGHT - CURVE_RADIUS + inner_curve_radius * math.sin(math.radians(45))), (OUTER_RADIUS - CURVE_RADIUS, CHANNEL_HEIGHT - WALL_THICKNESS), (0, CHANNEL_HEIGHT - WALL_THICKNESS)])
s3d.cut(outer, cavity)
s3d.hole(outer, HOLE_DIAMETER, depth=CHANNEL_HEIGHT + WALL_THICKNESS, on=s3d.ring(3, OUTER_RADIUS - WALL_THICKNESS / 2))
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=30)