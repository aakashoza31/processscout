import sand3d as s3d
import math

HALF_WIDTH = 45
SIDE_INNER_X = 37
SIDE_HEIGHT = 35
RECESS_HEIGHT = 8
RAMP_START_HEIGHT = 30
RAMP_INNER_X = 10
ARCH_LEG_X = 4
ARCH_SPRING_HEIGHT = 30.83
ARCH_TOP_HEIGHT = 50
HOLE_CENTER_Y = 40
HOLE_RADIUS = 5.5
EXTRUSION_DEPTH = 60
EXTRUSION_OFFSET = 25

arch_radius = math.sqrt(ARCH_LEG_X ** 2 + (ARCH_TOP_HEIGHT - ARCH_SPRING_HEIGHT) ** 2)
arch_center_y = ARCH_TOP_HEIGHT - arch_radius
arc_start = math.degrees(math.atan2(ARCH_SPRING_HEIGHT - arch_center_y, ARCH_LEG_X))

body = s3d.extrude("Bracket", s3d.poly([
    (-HALF_WIDTH, 0),
    (HALF_WIDTH, 0),
    (HALF_WIDTH, SIDE_HEIGHT),
    (SIDE_INNER_X, SIDE_HEIGHT),
    (SIDE_INNER_X, RAMP_START_HEIGHT),
    (RAMP_INNER_X, HOLE_CENTER_Y),
    (ARCH_LEG_X, ARCH_SPRING_HEIGHT),
    s3d.arc(center=(0, arch_center_y), r=arch_radius, start=arc_start, end=180-arc_start),
    (-RAMP_INNER_X, HOLE_CENTER_Y),
    (-SIDE_INNER_X, RAMP_START_HEIGHT),
    (-SIDE_INNER_X, SIDE_HEIGHT),
    (-HALF_WIDTH, SIDE_HEIGHT),
]), EXTRUSION_DEPTH)
s3d.hole(body, HOLE_RADIUS * 2, on=(0, HOLE_CENTER_Y))