import sand3d as s3d
import math

OUTER_DIAMETER = 80
PULLEY_WIDTH = 20
BORE_DIAMETER = 20
BEARING_SEAT_DIAMETER = 30
BEARING_SEAT_DEPTH = 8
V_GROOVE_ANGLE = 30
V_GROOVE_DEPTH = 8
VENT_SLOT_WIDTH = 5
VENT_SLOT_LENGTH = 10
VENT_SLOT_DEPTH = 2
VENT_SLOT_ANGLE_SPACING = 120

pulley = s3d.cylinder("Pulley", OUTER_DIAMETER, PULLEY_WIDTH)
s3d.hole(pulley, BORE_DIAMETER)
s3d.hole(pulley, BEARING_SEAT_DIAMETER, depth=BEARING_SEAT_DEPTH + V_GROOVE_DEPTH / 2, on=pulley.face("top"))
groove_half_width = V_GROOVE_DEPTH * math.tan(math.radians(V_GROOVE_ANGLE / 2))
groove = s3d.extrude("VGroove", s3d.poly([(OUTER_DIAMETER / 2 + V_GROOVE_DEPTH, PULLEY_WIDTH / 2), (OUTER_DIAMETER / 2 - V_GROOVE_DEPTH, PULLEY_WIDTH / 2 - groove_half_width), (OUTER_DIAMETER / 2 - V_GROOVE_DEPTH, PULLEY_WIDTH / 2 + groove_half_width)]), PULLEY_WIDTH)
groove = s3d.at(groove, rx=90)
s3d.cut(pulley, groove)
slot_depth = PULLEY_WIDTH + V_GROOVE_DEPTH
slot = s3d.box("VentSlot", VENT_SLOT_WIDTH, VENT_SLOT_LENGTH, slot_depth)
slots = s3d.at(slot, on=s3d.ring(3, OUTER_DIAMETER / 2 - VENT_SLOT_DEPTH - 2), z=-(slot_depth - PULLEY_WIDTH) / 2)
s3d.cut(pulley, slots)