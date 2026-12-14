import sand3d as s3d
import math
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
TAB_WIDTH = 30.0
TAB_HEIGHT = 15.0
TAB_THICKNESS = 4.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
HEX_DIA = 6.0
HEX_SPACING = 12.0
CHAMFER_SIZE = 0.7
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 12.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT + 0.01, TAB_THICKNESS), y=-PLATE_WIDTH / 2 - TAB_HEIGHT / 2 + 0.005)
s3d.join(plate, tab)
ribs = [
    s3d.at(s3d.box("rib", PLATE_LENGTH - 2 * RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), y=PLATE_WIDTH / 2 - RIB_THICKNESS / 2, z=PLATE_THICKNESS / 2),
    s3d.at(s3d.box("rib", PLATE_LENGTH - 2 * RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), y=-PLATE_WIDTH / 2 + RIB_THICKNESS / 2, z=PLATE_THICKNESS / 2),
    s3d.at(s3d.box("rib", RIB_THICKNESS, PLATE_WIDTH - 2 * RIB_THICKNESS, RIB_HEIGHT), x=-PLATE_LENGTH / 2 + RIB_THICKNESS / 2, z=PLATE_THICKNESS / 2),
    s3d.at(s3d.box("rib", RIB_THICKNESS, PLATE_WIDTH - 2 * RIB_THICKNESS, RIB_HEIGHT), x=PLATE_LENGTH / 2 - RIB_THICKNESS / 2, z=PLATE_THICKNESS / 2),
]
s3d.join(plate, ribs)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(y=-PLATE_WIDTH / 2 - TAB_HEIGHT / 2))
row_pitch = HEX_SPACING * math.sqrt(3) / 2
row_count = 5
hex_cuts = []
for row in range(row_count):
    y = -PLATE_WIDTH / 2 + HEX_SPACING / 2 + row * row_pitch
    count = 7 if row % 2 == 0 else 6
    x_start = -PLATE_LENGTH / 2 + HEX_SPACING / 2 + (HEX_SPACING / 2 if row % 2 else 0)
    frames = s3d.grid(count, 1, HEX_SPACING).move(x=x_start + (count - 1) * HEX_SPACING / 2, y=y)
    cutters = s3d.at(s3d.extrude("hex cutter", s3d.polygon(6, HEX_DIA), PLATE_THICKNESS + RIB_HEIGHT + 2 * CHAMFER_SIZE), on=frames, z=-CHAMFER_SIZE)
    hex_cuts.append(cutters)
s3d.cut(plate, *hex_cuts)