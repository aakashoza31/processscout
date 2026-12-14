import sand3d as s3d
import math

OUTER_RADIUS = 30
WALL_THICKNESS = 3
TOTAL_HEIGHT = 60
LID_RECESS_HEIGHT = 10
LID_OPENING_RADIUS = 15
FILLET_RADIUS = 2
HOLE_DIAMETER = 4
NUM_HOLES = 6
HOLE_PATTERN_RADIUS = OUTER_RADIUS - WALL_THICKNESS / 2
BOSS_RADIUS = 5
BOSS_HEIGHT = 15

body = s3d.cylinder("body", OUTER_RADIUS * 2, TOTAL_HEIGHT - LID_RECESS_HEIGHT)
neck = s3d.at(s3d.cylinder("neck", LID_OPENING_RADIUS * 2, LID_RECESS_HEIGHT), z=TOTAL_HEIGHT - LID_RECESS_HEIGHT)
s3d.join(body, neck)
lower_cavity_height = TOTAL_HEIGHT - LID_RECESS_HEIGHT - 2 * WALL_THICKNESS
lower_cavity = s3d.at(s3d.cylinder("lower cavity", (OUTER_RADIUS - WALL_THICKNESS) * 2, lower_cavity_height), z=WALL_THICKNESS)
upper_cavity_height = LID_RECESS_HEIGHT - 2 * WALL_THICKNESS
upper_cavity = s3d.at(s3d.cylinder("upper cavity", (LID_OPENING_RADIUS - WALL_THICKNESS) * 2, upper_cavity_height), z=TOTAL_HEIGHT - WALL_THICKNESS - upper_cavity_height)
s3d.join(lower_cavity, upper_cavity)
s3d.cut(body, lower_cavity)
s3d.fillet(body, FILLET_RADIUS, edges="all")
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=-BOSS_HEIGHT)
s3d.join(body, boss)
holes = s3d.ring(NUM_HOLES, HOLE_PATTERN_RADIUS)
s3d.hole(body, HOLE_DIAMETER, depth=WALL_THICKNESS * 3, on=holes)
