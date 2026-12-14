import sand3d as s3d
import math

GEAR_THICKNESS = 10.0
OUTER_PITCH_RADIUS = 40.0
INNER_PITCH_RADIUS = 30.0
TOOTH_HEIGHT_OUTER = 5.0
TOOTH_HEIGHT_INNER = 4.0
TEETH_PER_ROW = 20
HUB_RADIUS = 12.0
HUB_HEIGHT = 8.0
CENTRAL_BORE_DIAMETER = 4.0
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_COUNT = 6
MOUNT_HOLE_RADIUS = 30.0

outer_base_radius = OUTER_PITCH_RADIUS - TOOTH_HEIGHT_OUTER
inner_base_radius = INNER_PITCH_RADIUS - TOOTH_HEIGHT_INNER
outer_tooth_angle = 360 / TEETH_PER_ROW * 0.8
inner_tooth_angle = 360 / TEETH_PER_ROW * 0.8
outer_tooth_width = outer_base_radius * math.radians(outer_tooth_angle)
inner_tooth_width = inner_base_radius * math.radians(inner_tooth_angle)

body = s3d.cylinder("gear", outer_base_radius * 2, GEAR_THICKNESS)
inner = s3d.cylinder("inner_body", inner_base_radius * 2, GEAR_THICKNESS)
s3d.join(body, inner)
hub = s3d.cylinder("hub", HUB_RADIUS * 2, HUB_HEIGHT)
s3d.join(body, hub)
outer_teeth = s3d.at(s3d.box("outer_tooth", outer_tooth_width, TOOTH_HEIGHT_OUTER, GEAR_THICKNESS), on=s3d.ring(TEETH_PER_ROW, outer_base_radius))
inner_teeth = s3d.at(s3d.box("inner_tooth", inner_tooth_width, TOOTH_HEIGHT_INNER, GEAR_THICKNESS), on=s3d.ring(TEETH_PER_ROW, inner_base_radius, start=9))
s3d.join(body, outer_teeth, inner_teeth)
s3d.hole(body, CENTRAL_BORE_DIAMETER, depth=GEAR_THICKNESS + GEAR_THICKNESS, on=(0, 0))
s3d.hole(body, MOUNT_HOLE_DIAMETER, depth=GEAR_THICKNESS + GEAR_THICKNESS, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))