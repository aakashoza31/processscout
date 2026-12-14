import sand3d as s3d
import math
GEAR_MAX_DIAMETER = 80.0
GEAR_THICKNESS = 15.0
HUB_DIAMETER = 30.0
HUB_HEIGHT = 5.0
RIM_WIDTH = 4.0
RIB_COUNT = 12
RIB_HEIGHT = 2.0
RIB_THICKNESS = 2.0
TOOTH_COUNT = 24
TOOTH_DEPTH = 5.0
CHAMFER_SIZE = 0.5
CENTER_HOLE_DIAMETER = 8.0
gear_radius = GEAR_MAX_DIAMETER / 2
rim_inner_radius = gear_radius - RIM_WIDTH
tooth_width = math.pi * GEAR_MAX_DIAMETER / TOOTH_COUNT * 0.5
cone = s3d.cone("gear core", 0, GEAR_THICKNESS, d2=2 * rim_inner_radius)
hub = s3d.cylinder("hub", HUB_DIAMETER, HUB_HEIGHT)
rim = s3d.cut(s3d.cylinder("rim", GEAR_MAX_DIAMETER, GEAR_THICKNESS), s3d.cylinder("rim opening", 2 * rim_inner_radius, GEAR_THICKNESS + 2))
result = s3d.join(cone, hub, rim)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, GEAR_THICKNESS), on=s3d.ring(RIB_COUNT, gear_radius))
teeth = s3d.at(s3d.box("tooth", tooth_width, TOOTH_DEPTH, GEAR_THICKNESS), on=s3d.ring(TOOTH_COUNT, gear_radius + TOOTH_DEPTH / 2))
s3d.join(result, ribs, teeth)
s3d.chamfer(result, CHAMFER_SIZE, angle=30)
s3d.hole(result, CENTER_HOLE_DIAMETER)
