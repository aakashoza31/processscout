import sand3d as s3d

BODY_RADIUS = 8.0
BODY_LENGTH = 23.0
END_FILLET_RADIUS = 3.5
HOLE_RADIUS = 2.5
SLOT_WIDTH = 0.5
CUTTER_SPAN = 30.0
SEGMENTS = 128
BODY_X_OFFSET = -0.0234
# SLOT_BANDS contains each slot band's transverse position and axial start/end, rounded to 0.01 mm.
SLOT_BANDS = [
    (-5.06, 2.83, -8.17),
    (-3.56, 8.34, -0.81),
    (-3.06, -9.01, 2.85),
    (-2.06, 8.76, -0.81),
]

body = s3d.cylinder("Part", 2 * BODY_RADIUS, BODY_LENGTH)
s3d.at(body, x=BODY_X_OFFSET)
s3d.fillet(body, END_FILLET_RADIUS, edges="top bottom")

def cut_slot(position, axial_start, axial_end, side):
    axial_low = min(axial_start, axial_end) + BODY_LENGTH / 2
    axial_length = abs(axial_end - axial_start)
    cutter = s3d.box("Slot", CUTTER_SPAN, SLOT_WIDTH, axial_length)
    s3d.at(cutter, x=BODY_X_OFFSET, y=side * (abs(position) - SLOT_WIDTH / 2), z=axial_low)
    s3d.cut(body, cutter)

cut_slot(SLOT_BANDS[0][0], SLOT_BANDS[0][1], SLOT_BANDS[0][2], -1)
cut_slot(SLOT_BANDS[0][0], SLOT_BANDS[0][1], SLOT_BANDS[0][2], 1)
cut_slot(SLOT_BANDS[1][0], SLOT_BANDS[1][1], SLOT_BANDS[1][2], -1)
cut_slot(SLOT_BANDS[1][0], SLOT_BANDS[1][1], SLOT_BANDS[1][2], 1)
cut_slot(SLOT_BANDS[2][0], SLOT_BANDS[2][1], SLOT_BANDS[2][2], -1)
cut_slot(SLOT_BANDS[2][0], SLOT_BANDS[2][1], SLOT_BANDS[2][2], 1)
cut_slot(SLOT_BANDS[3][0], SLOT_BANDS[3][1], SLOT_BANDS[3][2], -1)
cut_slot(SLOT_BANDS[3][0], SLOT_BANDS[3][1], SLOT_BANDS[3][2], 1)

s3d.hole(body, 2 * HOLE_RADIUS)