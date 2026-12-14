import sand3d as s3d

THICKNESS = 9.525
LEFT_X = -1027.18
RIGHT_X = 1411.22
BOTTOM_Y = -234.24
SHOULDER_Y = -196.14
LEFT_SHOULDER_X = -670.66
RIGHT_SHOULDER_X = 1054.71
PEAK_X = 192.02
PEAK_Y = 1023.06
SHOULDER_Y_HIGH = 666.55
SLOT_WIDTH = 1.5875
SLOT_HEIGHT = 1.5875
SLOT_CENTER_Y = (3.175 + 4.7625) / 2
SLOT_PITCH = 152.4

plate = s3d.extrude("plate", s3d.poly([
    (LEFT_X, SHOULDER_Y),
    (LEFT_SHOULDER_X, SHOULDER_Y_HIGH),
    (PEAK_X, PEAK_Y),
    (RIGHT_SHOULDER_X, SHOULDER_Y_HIGH),
    (RIGHT_X, SHOULDER_Y),
    (RIGHT_X, BOTTOM_Y),
    (LEFT_X, BOTTOM_Y),
]), THICKNESS)
plate = s3d.at(plate, x=-(LEFT_X + RIGHT_X) / 2, y=-(BOTTOM_Y + PEAK_Y) / 2)
slots = s3d.extrude("slot_tool", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), THICKNESS * 2)
slots = s3d.at(slots, z=-THICKNESS / 2, on=s3d.grid(14, 1, SLOT_PITCH).move(x=-722.38 + 13 * SLOT_PITCH / 2, y=SLOT_CENTER_Y))
first = s3d.at(s3d.extrude("slot_tool_first", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), THICKNESS * 2), x=-874.78, y=SLOT_CENTER_Y, z=-THICKNESS / 2)
s3d.cut(plate, slots, first)
