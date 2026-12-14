import sand3d as s3d
import math

WHEEL_RADIUS = 31.75
PLATE_THICKNESS = 6.35
RECESS_OUTER_RADIUS = 19.05
RECESS_INNER_RADIUS = 4.43
RECESS_DEPTH = 3.175
HUB_RADIUS = 3.175
HUB_HEIGHT = 5.08
SPOKE_COUNT = 12
SPOKE_INNER_RADIUS = 4.191
SPOKE_OUTER_RADIUS = 28.1
SPOKE_OPENING_ANGLE = 17.0
RIM_SLOT_COUNT = 12
RIM_SLOT_DEPTH = 0.762
RIM_SLOT_WIDTH = 0.669

wheel = s3d.at(s3d.cylinder("Wheel", WHEEL_RADIUS * 2, PLATE_THICKNESS), z=HUB_HEIGHT)
inner_half = math.radians(SPOKE_OPENING_ANGLE / 2)
outer_half = math.radians(SPOKE_OPENING_ANGLE * 0.71)
opening = s3d.extrude("Spoke opening", s3d.poly([
    (SPOKE_INNER_RADIUS * math.cos(-inner_half), SPOKE_INNER_RADIUS * math.sin(-inner_half)),
    (SPOKE_OUTER_RADIUS * math.cos(-outer_half), SPOKE_OUTER_RADIUS * math.sin(-outer_half)),
    (SPOKE_OUTER_RADIUS * math.cos(outer_half), SPOKE_OUTER_RADIUS * math.sin(outer_half)),
    (SPOKE_INNER_RADIUS * math.cos(inner_half), SPOKE_INNER_RADIUS * math.sin(inner_half))
]), PLATE_THICKNESS + 2)
s3d.cut(wheel, s3d.at(opening, on=s3d.ring(SPOKE_COUNT, 0), z=HUB_HEIGHT - 1))
slot = s3d.extrude("Rim notch", s3d.rect(RIM_SLOT_DEPTH, RIM_SLOT_WIDTH), PLATE_THICKNESS + 2)
s3d.cut(wheel, s3d.at(slot, on=s3d.ring(RIM_SLOT_COUNT, WHEEL_RADIUS - RIM_SLOT_DEPTH / 2), z=HUB_HEIGHT - 1))
recess = s3d.at(s3d.tube("Annular recess", RECESS_OUTER_RADIUS * 2, RECESS_INNER_RADIUS * 2, RECESS_DEPTH), z=HUB_HEIGHT + PLATE_THICKNESS - RECESS_DEPTH)
s3d.cut(wheel, recess)
boss = s3d.cylinder("Hub", HUB_RADIUS * 2, HUB_HEIGHT)