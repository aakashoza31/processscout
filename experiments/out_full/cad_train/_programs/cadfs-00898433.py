import sand3d as s3d

BASE_HALF_WIDTH = 5
BASE_HALF_LENGTH = 8
BASE_THICKNESS = 2
PAD_HALF_WIDTH = 3
PAD_HEIGHT = 1.5
PAD_CENTER_Y = 6.87
BAR_INNER_X = 3.24
BAR_OUTER_X = 4.74
BAR_INNER_Y = 0.969
BAR_OUTER_Y = 6.97
CENTER_PAD_LEFT = -2.97
CENTER_PAD_RIGHT = 3.03
CENTER_PAD_BOTTOM = -0.744
CENTER_PAD_TOP = 0.756
RAISED_HEIGHT = 2
CHAMFER_WIDTH = 0.7

base = s3d.box("Base", 2 * BASE_HALF_WIDTH, 2 * BASE_HALF_LENGTH, BASE_THICKNESS)
pad_neg_y = s3d.extrude("Pad negative y", s3d.rect(2 * PAD_HALF_WIDTH, PAD_HEIGHT), RAISED_HEIGHT)
pad_pos_y = s3d.extrude("Pad positive y", s3d.rect(2 * PAD_HALF_WIDTH, PAD_HEIGHT), RAISED_HEIGHT)
center_pad = s3d.extrude("Center pad", s3d.rect(CENTER_PAD_RIGHT - CENTER_PAD_LEFT, CENTER_PAD_TOP - CENTER_PAD_BOTTOM), RAISED_HEIGHT)
bar = s3d.extrude("Side pad", s3d.rect(BAR_OUTER_X - BAR_INNER_X, BAR_OUTER_Y - BAR_INNER_Y), RAISED_HEIGHT)
pads = [
    s3d.at(s3d.chamfer(pad_neg_y, CHAMFER_WIDTH), x=0, y=-PAD_CENTER_Y, z=BASE_THICKNESS - 0.001),
    s3d.at(s3d.chamfer(pad_pos_y, CHAMFER_WIDTH), x=0, y=PAD_CENTER_Y, z=BASE_THICKNESS - 0.001),
    s3d.at(s3d.chamfer(center_pad, CHAMFER_WIDTH), x=(CENTER_PAD_LEFT + CENTER_PAD_RIGHT) / 2, y=(CENTER_PAD_BOTTOM + CENTER_PAD_TOP) / 2, z=BASE_THICKNESS - 0.001),
    s3d.at(s3d.chamfer(bar, CHAMFER_WIDTH), x=(BAR_INNER_X + BAR_OUTER_X) / 2, y=(BAR_INNER_Y + BAR_OUTER_Y) / 2, z=BASE_THICKNESS - 0.001),
    s3d.at(s3d.chamfer(s3d.copy(bar), CHAMFER_WIDTH), x=-(BAR_INNER_X + BAR_OUTER_X) / 2, y=(BAR_INNER_Y + BAR_OUTER_Y) / 2, z=BASE_THICKNESS - 0.001),
    s3d.at(s3d.chamfer(s3d.copy(bar), CHAMFER_WIDTH), x=(BAR_INNER_X + BAR_OUTER_X) / 2, y=-(BAR_INNER_Y + BAR_OUTER_Y) / 2, z=BASE_THICKNESS - 0.001),
    s3d.at(s3d.chamfer(s3d.copy(bar), CHAMFER_WIDTH), x=-(BAR_INNER_X + BAR_OUTER_X) / 2, y=-(BAR_INNER_Y + BAR_OUTER_Y) / 2, z=BASE_THICKNESS - 0.001),
]
s3d.join(base, pads)