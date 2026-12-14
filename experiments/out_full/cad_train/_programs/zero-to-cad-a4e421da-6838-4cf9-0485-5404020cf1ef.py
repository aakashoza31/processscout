import sand3d as s3d
import math

NUM_TEETH = 24
GEAR_PITCH_DIAMETER = 60.0
TOOTH_HEIGHT = 8.0
WALL_THICKNESS = 4.0
GEAR_THICKNESS = 12.0
BORE_DIAMETER = 12.0
FILLET_RADIUS = 2.0
HUB_HOLE_DIAMETER = 6.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_RADIUS = 18.0

outer_radius = GEAR_PITCH_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
half_tooth_angle = math.radians(360 / NUM_TEETH * 0.6 / 2)
root_radius = inner_radius - 0.01
outer_tooth_radius = outer_radius + TOOTH_HEIGHT
root_x = root_radius * math.cos(half_tooth_angle)
root_y = root_radius * math.sin(half_tooth_angle)
tip_x = outer_tooth_radius * math.cos(half_tooth_angle)
tip_y = outer_tooth_radius * math.sin(half_tooth_angle)

hub = s3d.cylinder("gear", GEAR_PITCH_DIAMETER - 2 * WALL_THICKNESS, GEAR_THICKNESS)
rim = s3d.tube("rim", GEAR_PITCH_DIAMETER, GEAR_PITCH_DIAMETER - 2 * WALL_THICKNESS, GEAR_THICKNESS)
s3d.join(hub, rim)
tooth = s3d.extrude("tooth", s3d.poly([(root_x, -root_y), (tip_x, -tip_y), (tip_x, tip_y), (root_x, root_y)]), GEAR_THICKNESS)
teeth = s3d.at(tooth, on=s3d.ring(NUM_TEETH, 0))
s3d.join(hub, teeth)
s3d.hole(hub, BORE_DIAMETER)
s3d.hole(hub, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))