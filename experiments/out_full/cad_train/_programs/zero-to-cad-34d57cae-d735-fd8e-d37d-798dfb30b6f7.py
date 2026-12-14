import sand3d as s3d
import math

OUTER_DIAMETER = 100.0
THICKNESS = 12.0
WALL_THICKNESS = 5.0
BORE_DIAMETER = 20.0
TOOTH_COUNT = 36
STUD_COUNT = 8
STUD_DIAMETER = 8.0
STUD_HEIGHT = 6.0
CHAMFER_SIZE = 0.8

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
tooth_pitch = 2 * math.pi * inner_radius / TOOTH_COUNT
tooth_width = tooth_pitch * 0.6
tooth_depth = WALL_THICKNESS * 0.7
stud_radius = outer_radius - WALL_THICKNESS / 2
cavity_depth = THICKNESS - 2 * WALL_THICKNESS

body = s3d.cylinder("gear body", OUTER_DIAMETER, THICKNESS)
s3d.hole(body, BORE_DIAMETER)
cavity = s3d.cylinder("cavity", inner_radius * 2, cavity_depth + WALL_THICKNESS)
s3d.cut(body, s3d.at(cavity, z=WALL_THICKNESS / 2))
tooth_tool = s3d.box("tooth space", tooth_depth, tooth_width, THICKNESS)
tooth_tool = s3d.at(tooth_tool, z=THICKNESS / 2)
s3d.cut(body, s3d.at(tooth_tool, on=s3d.ring(TOOTH_COUNT, inner_radius - tooth_depth / 2)))
studs = s3d.at(s3d.cylinder("stud", STUD_DIAMETER, STUD_HEIGHT), z=THICKNESS, on=s3d.ring(STUD_COUNT, stud_radius))
s3d.join(body, studs)
s3d.chamfer(body, CHAMFER_SIZE, edges="top", angle=30)
