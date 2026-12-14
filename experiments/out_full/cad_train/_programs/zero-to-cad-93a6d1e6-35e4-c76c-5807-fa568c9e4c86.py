import sand3d as s3d
import math
GEAR_HEIGHT = 20.0
CONE_TAPER_ANGLE = 10.0
ROOT_RADIUS = 30.0
OUTER_RADIUS = 40.0
TOOTH_COUNT = 20
TOOTH_CLEARANCE_FACTOR = 0.6
CENTER_HOLE_DIAMETER = 5.0
gear = s3d.extrude("Gear", s3d.circle(2 * ROOT_RADIUS), GEAR_HEIGHT, taper=CONE_TAPER_ANGLE)
tooth_width = 2 * math.pi * ROOT_RADIUS / TOOTH_COUNT * TOOTH_CLEARANCE_FACTOR
tooth_height = OUTER_RADIUS - ROOT_RADIUS
tooth_center_radius = ROOT_RADIUS + tooth_height / 2
tool = s3d.at(s3d.box("tooth slot", tooth_width, GEAR_HEIGHT * 1.2, tooth_height), y=tooth_center_radius, z=(GEAR_HEIGHT - tooth_height) / 2)
s3d.cut(gear, s3d.at(tool, on=s3d.ring(TOOTH_COUNT, 0, start=90, angle=360)))
s3d.hole(gear, CENTER_HOLE_DIAMETER)
