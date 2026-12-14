import sand3d as s3d
import math

OVERALL_RADIUS = 40
WALL_THICKNESS = 3
HEIGHT = 30
LIP_HEIGHT = 5
LIP_EXTENSION = 6
RIB_WIDTH = 4
RIB_HEIGHT = 10
RIB_DEPTH = 2
RIB_COUNT = 12
FILLET_RADIUS = 1
CHAMFER_DISTANCE = 0.5

inner_radius = OVERALL_RADIUS - WALL_THICKNESS
lip_outer_radius = OVERALL_RADIUS + LIP_EXTENSION
profile = s3d.poly([(0, 0), (0, HEIGHT), (inner_radius, HEIGHT), (inner_radius, HEIGHT + LIP_HEIGHT), (lip_outer_radius, HEIGHT + LIP_HEIGHT), (lip_outer_radius, 0)], fillet=FILLET_RADIUS)
shell = s3d.revolve("Shell", profile)
center_radius = math.hypot(lip_outer_radius, HEIGHT / 2)
phase = math.degrees(math.atan2(HEIGHT / 2, lip_outer_radius))
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH), rz=-phase, z=0)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, center_radius, start=phase))
s3d.join(shell, ribs)