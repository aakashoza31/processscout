import sand3d as s3d
import math

LARGE_BASE = 60
SMALL_BASE = 30
BLOCK_HEIGHT = 80
WALL_THICKNESS = 3
FILLET_RADIUS = 5
CENTRAL_HOLE_DIAMETER = 12

large_radius = LARGE_BASE / 2
small_radius = SMALL_BASE / 2
central_hole_radius = CENTRAL_HOLE_DIAMETER / 2
slope = (large_radius - small_radius) / BLOCK_HEIGHT
slope_angle = math.atan(slope)
fillet_center_r = small_radius - FILLET_RADIUS * math.cos(slope_angle)
fillet_center_z = BLOCK_HEIGHT - FILLET_RADIUS
tangent_r = fillet_center_r + FILLET_RADIUS * math.cos(slope_angle)
tangent_z = fillet_center_z + FILLET_RADIUS * math.sin(slope_angle)

body = s3d.revolve("Frustum", [(central_hole_radius, 0), (large_radius, 0), (tangent_r, tangent_z), (fillet_center_r, BLOCK_HEIGHT), (central_hole_radius, BLOCK_HEIGHT)])