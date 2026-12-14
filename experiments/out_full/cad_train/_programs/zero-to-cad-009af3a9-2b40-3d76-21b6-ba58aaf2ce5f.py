import sand3d as s3d
import math

BASE_DIAMETER = 60.0
THICKNESS = 8.0
TOOTH_COUNT = 12
TOOTH_HEIGHT = 6.0
TOOTH_WIDTH_FACTOR = 0.6
HUB_HOLE_DIAMETER = 4.0
HUB_HOLE_OFFSET = 8.0
CENTRAL_HOLE_DIAMETER = 10.0
CHAMFER = 0.5
CBORE_DIAMETER = 7.0
CBORE_DEPTH = 2.0
OVERLAP = 0.5

base_radius = BASE_DIAMETER / 2
pitch_angle = 360 / TOOTH_COUNT
tooth_angle = pitch_angle * TOOTH_WIDTH_FACTOR
tooth_width = BASE_DIAMETER * math.sin(math.radians(tooth_angle) / 2)
tooth_center_radius = base_radius - OVERLAP + TOOTH_HEIGHT / 2
cutter_extra_depth = THICKNESS + 2 * CHAMFER

disc = s3d.extrude("disc", s3d.circle(BASE_DIAMETER), THICKNESS)
s3d.chamfer(disc, CHAMFER, edges="top bottom", angle=30)
teeth = s3d.at(s3d.box("tooth", THICKNESS, TOOTH_HEIGHT, tooth_width), on=s3d.ring(TOOTH_COUNT, tooth_center_radius), z=-tooth_width / 2)
s3d.join(disc, teeth)
s3d.hole(disc, CENTRAL_HOLE_DIAMETER)
s3d.hole(disc, HUB_HOLE_DIAMETER, on=s3d.ring(2, HUB_HOLE_OFFSET), cbore=(CBORE_DIAMETER, CBORE_DEPTH))