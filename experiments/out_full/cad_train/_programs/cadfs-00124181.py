import sand3d as s3d
import math

WHEEL_RADIUS = 25.0
WHEEL_THICKNESS = 7.0
HUB_RADIUS = 5.0
HUB_HEIGHT = 6.0
GROOVE_INNER_RADIUS = 24.4
GROOVE_DEPTH = 5.0
GROOVE_START_HEIGHT = 1.0
OPENING_INNER_RADIUS = 10.0
OPENING_OUTER_RADIUS = 20.0
SLOT_WIDTH = 5.0
SLOT_INNER_Y = -9.68
SLOT_OUTER_Y = -20.32
HUB_SLOT_HALF_WIDTH = 2.15
HUB_SLOT_HALF_HEIGHT = 1.825
HUB_SLOT_END_X = 2.82

wheel = s3d.cylinder("wheel", 2 * WHEEL_RADIUS, WHEEL_THICKNESS)
hub = s3d.at(s3d.cylinder("hub", 2 * HUB_RADIUS, HUB_HEIGHT), z=WHEEL_THICKNESS)
s3d.join(wheel, hub)
groove_outer = s3d.cylinder("groove outer", 2 * (WHEEL_RADIUS + 0.1), GROOVE_DEPTH)
groove_inner = s3d.cylinder("groove inner", 2 * GROOVE_INNER_RADIUS, GROOVE_DEPTH + 2)
groove = s3d.cut(groove_outer, groove_inner)
s3d.at(groove, z=GROOVE_START_HEIGHT)
s3d.cut(wheel, groove)
sector_a = s3d.extrude("web opening", s3d.poly([
    s3d.arc(r=OPENING_OUTER_RADIUS, start=23, end=37),
    (OPENING_INNER_RADIUS * math.cos(math.radians(37)), OPENING_INNER_RADIUS * math.sin(math.radians(37))),
    s3d.arc(r=OPENING_INNER_RADIUS, start=37, end=23),
    (OPENING_OUTER_RADIUS * math.cos(math.radians(23)), OPENING_OUTER_RADIUS * math.sin(math.radians(23))),
]), WHEEL_THICKNESS + 2)
sector_b = s3d.copy(sector_a)
s3d.at(sector_b, rz=120)
s3d.cut(wheel, sector_a, sector_b)
slot_length = abs(SLOT_OUTER_Y - SLOT_INNER_Y)
slot_center_y = (SLOT_OUTER_Y + SLOT_INNER_Y) / 2
slot = s3d.at(s3d.box("bottom opening", SLOT_WIDTH, slot_length, WHEEL_THICKNESS + 2), y=slot_center_y, z=-1)
s3d.cut(wheel, slot)
hub_slot_length = 2 * (HUB_SLOT_END_X + HUB_SLOT_HALF_HEIGHT)
hub_cut = s3d.extrude("hub slot cutter", s3d.slot(hub_slot_length, 2 * HUB_SLOT_HALF_HEIGHT), HUB_HEIGHT + 2)
hub_cut = s3d.at(hub_cut, z=WHEEL_THICKNESS - 1)
s3d.cut(wheel, hub_cut)
s3d.soften(wheel, 0.35, angle=30)
