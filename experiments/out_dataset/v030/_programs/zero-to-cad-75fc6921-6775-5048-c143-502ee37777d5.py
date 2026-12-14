import sand3d as s3d

LEG_WIDTH = 30.0
LEG_LENGTH_VERTICAL = 80.0
LEG_LENGTH_HORIZONTAL = 60.0
MATERIAL_THICKNESS = 6.0
INNER_FILLET_RADIUS = 4.0
HOLE_DIAMETER = 7.0
HOLE_SPACING = 20.0
HOLE_OFFSET_FROM_TOP = 15.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 4.0
SLOT_OFFSET_FROM_OUTER = 8.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 10.0
RIB_SPACING = 15.0

W = LEG_WIDTH
H = RIB_HEIGHT
T = RIB_THICKNESS
P = RIB_SPACING
L = LEG_LENGTH_HORIZONTAL
V = LEG_LENGTH_VERTICAL
profile = s3d.poly([
    (W - W, V - V),
    (L, V - V),
    (L, W),
    (W + H / 2, W),
    (W + H / 2, W + T),
    (W + H / 2 - T, W + T),
    (W + H / 2 - T, W),
    (L - P / 2 + H / 2, W),
    (L - P / 2 + H / 2, W + T),
    (L - P / 2 - H / 2, W + T),
    (L - P / 2 - H / 2, W),
    (L - P + P / 2 + H / 2, W),
    (L - P + P / 2 + H / 2, W + T),
    (L - P + P / 2 - H / 2, W + T),
    (L - P + P / 2 - H / 2, W),
    (W, W),
    (W, W + P / 2 - H / 2),
    (W, W + P / 2 - H / 2),
    (W + T, W + P / 2 - H / 2),
    (W + T, W + P / 2 + H / 2),
    (W, W + P / 2 + H / 2),
    (W, W + P + P / 2 - H / 2),
    (W + T, W + P + P / 2 - H / 2),
    (W + T, W + P + P / 2 + H / 2),
    (W, W + P + P / 2 + H / 2),
    (W, W + 2 * P + P / 2 - H / 2),
    (W + T, W + 2 * P + P / 2 - H / 2),
    (W + T, W + 2 * P + P / 2 + H / 2),
    (W, W + 2 * P + P / 2 + H / 2),
    (W, V),
    s3d.arc(center=(INNER_FILLET_RADIUS, V - INNER_FILLET_RADIUS), r=INNER_FILLET_RADIUS, start=90, end=180),
])
bracket = s3d.extrude("LMountBracket", profile, MATERIAL_THICKNESS)
s3d.transform(bracket, x=-L / 2, y=-V / 2)