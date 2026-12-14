import sand3d as s3d
import math

GEAR_HEIGHT = 50.0
OUTER_RADIUS = 30.0
INNER_RADIUS = 15.0
SHELL_THICKNESS = 3.0
TOOTH_COUNT = 24
TOOTH_DEPTH = 2.5
PAD_COUNT = 6
PAD_RADIUS = 4.0
PAD_THICKNESS = 5.0
PAD_DISTANCE = OUTER_RADIUS + 2.0
CHAMFER_DIST = 0.5
SHAFT_DIAMETER = 6.0

cone_slope = (OUTER_RADIUS - INNER_RADIUS) / GEAR_HEIGHT
offset_radial = SHELL_THICKNESS * math.sqrt(1.0 + cone_slope ** 2)
cavity_bottom_z = SHELL_THICKNESS
cavity_top_z = GEAR_HEIGHT - SHELL_THICKNESS
cavity_bottom_radius = OUTER_RADIUS - cone_slope * cavity_bottom_z - offset_radial
cavity_top_radius = OUTER_RADIUS - cone_slope * cavity_top_z - offset_radial

body = s3d.cone("Gear shell", 2 * OUTER_RADIUS, GEAR_HEIGHT, d2=2 * INNER_RADIUS)
cavity_height = cavity_top_z - cavity_bottom_z
cavity = s3d.at(s3d.cone("Cavity", 2 * cavity_bottom_radius, cavity_height, d2=2 * cavity_top_radius), z=cavity_bottom_z)
s3d.cut(body, cavity)
s3d.chamfer(body, CHAMFER_DIST)

radius_mid = (OUTER_RADIUS + INNER_RADIUS) / 2.0
tooth_width = 2 * math.pi * radius_mid * (360.0 / TOOTH_COUNT * 0.6 / 360.0)
slot = s3d.box("tooth slot", tooth_width, TOOTH_DEPTH, GEAR_HEIGHT + 2 * SHELL_THICKNESS)
slots = s3d.at(slot, on=s3d.ring(TOOTH_COUNT, radius_mid), z=-SHELL_THICKNESS)
s3d.cut(body, slots)

pads = s3d.at(s3d.cylinder("mounting pad", 2 * PAD_RADIUS, PAD_THICKNESS), on=s3d.ring(PAD_COUNT, PAD_DISTANCE))
s3d.join(body, pads)
s3d.hole(body, SHAFT_DIAMETER, on=(0, 0))