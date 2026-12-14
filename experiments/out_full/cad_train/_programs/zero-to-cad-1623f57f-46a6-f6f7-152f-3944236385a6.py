import sand3d as s3d
import math

HUB_RADIUS = 20.0
HUB_THICKNESS = 12.0
CENTRAL_HOLE_DIAMETER = 6.0
INNER_TOOTH_COUNT = 16
INNER_TOOTH_HEIGHT = 5.0
INNER_TOOTH_WIDTH_DEG = 360.0 / INNER_TOOTH_COUNT * 0.8
OUTER_RING_RADIUS = 35.0
OUTER_TOOTH_COUNT = 20
OUTER_TOOTH_HEIGHT = 7.0
OUTER_TOOTH_WIDTH_DEG = 360.0 / OUTER_TOOTH_COUNT * 0.8
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_RADIUS = HUB_RADIUS - 5.0
CHAMFER_DIST = 0.5
SLOT_WIDTH = 6.0
SLOT_HEIGHT = HUB_THICKNESS * 0.6

base = s3d.cylinder("Gear", OUTER_RING_RADIUS * 2, HUB_THICKNESS)
tooth_half_angle = math.radians(OUTER_TOOTH_WIDTH_DEG / 2)
tooth_profile = s3d.poly([
    (OUTER_RING_RADIUS * math.cos(-tooth_half_angle), OUTER_RING_RADIUS * math.sin(-tooth_half_angle)),
    ((OUTER_RING_RADIUS + OUTER_TOOTH_HEIGHT) * math.cos(-tooth_half_angle), (OUTER_RING_RADIUS + OUTER_TOOTH_HEIGHT) * math.sin(-tooth_half_angle)),
    ((OUTER_RING_RADIUS + OUTER_TOOTH_HEIGHT) * math.cos(tooth_half_angle), (OUTER_RING_RADIUS + OUTER_TOOTH_HEIGHT) * math.sin(tooth_half_angle)),
    (OUTER_RING_RADIUS * math.cos(tooth_half_angle), OUTER_RING_RADIUS * math.sin(tooth_half_angle)),
])
tooth = s3d.chamfer(s3d.extrude("Outer tooth", tooth_profile, HUB_THICKNESS), CHAMFER_DIST, angle=1.0)
teeth = s3d.at(tooth, on=s3d.ring(OUTER_TOOTH_COUNT, 0))
s3d.join(base, teeth)
s3d.hole(base, CENTRAL_HOLE_DIAMETER)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_RADIUS, start=0))
slot = s3d.box("Slot cutter", SLOT_WIDTH, SLOT_HEIGHT, HUB_THICKNESS * 3)
slot = s3d.at(slot, z=-HUB_THICKNESS)
s3d.cut(base, slot)