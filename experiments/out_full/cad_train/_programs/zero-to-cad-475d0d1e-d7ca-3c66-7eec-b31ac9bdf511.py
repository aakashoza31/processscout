import sand3d as s3d

BASE_LENGTH = 100.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 6.0
RIB_SPACING = 12.0
RIB_MARGIN = 10.0
BLIND_HOLE_DIAMETER = 8.0
BLIND_HOLE_DEPTH = 3.0
HOLE_ROWS = 3
HOLE_COLS = 4
HOLE_MARGIN = 12.0
CHAMFER_SIZE = 0.5

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
rim_outer = s3d.extrude("rim outer", s3d.rect(BASE_LENGTH, BASE_WIDTH), RIB_HEIGHT)
rim_inner = s3d.at(s3d.extrude("rim inner", s3d.rect(BASE_LENGTH - 2 * RIB_WIDTH, BASE_WIDTH - 2 * RIB_WIDTH), RIB_HEIGHT + BASE_THICKNESS), z=-BASE_THICKNESS)
rim = s3d.at(s3d.cut(rim_outer, rim_inner), z=BASE_THICKNESS)
s3d.join(base, rim)

def side_ribs(length, horizontal):
    count = int((length - 2 * RIB_MARGIN) // RIB_SPACING) + 1
    if horizontal:
        profile = s3d.rect(RIB_WIDTH, RIB_HEIGHT)
        first = -length / 2 + RIB_MARGIN
        last = first + (count - 1) * RIB_SPACING
        frames = s3d.grid(count, 1, RIB_SPACING).move(x=(first + last) / 2)
    else:
        profile = s3d.rect(RIB_HEIGHT, RIB_WIDTH)
        first = -length / 2 + RIB_MARGIN
        last = first + (count - 1) * RIB_SPACING
        frames = s3d.grid(1, count, 0, RIB_SPACING).move(y=(first + last) / 2)
    ribs = s3d.at(s3d.extrude("rib", profile, RIB_HEIGHT), on=frames, z=BASE_THICKNESS)
    s3d.join(base, ribs)

side_ribs(BASE_WIDTH, False)
side_ribs(BASE_LENGTH, True)

spacing_x = (BASE_LENGTH - 2 * HOLE_MARGIN) / (HOLE_COLS - 1)
spacing_y = (BASE_WIDTH - 2 * HOLE_MARGIN) / (HOLE_ROWS - 1)
holes = s3d.grid(HOLE_COLS, HOLE_ROWS, spacing_x, spacing_y).move(x=-BASE_LENGTH / 2 + HOLE_MARGIN + (HOLE_COLS - 1) * spacing_x / 2, y=-BASE_WIDTH / 2 + HOLE_MARGIN + (HOLE_ROWS - 1) * spacing_y / 2)
s3d.hole(base, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=holes)