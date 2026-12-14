import sand3d as s3d

BASE_RADIUS = 21.5
BASE_THICKNESS = 5.0
INNER_RADIUS = 13.5
TAB_OUTER_RADIUS = 15.5
TAB_WIDTH = 2.04
TAB_HEIGHT = 6.0
WALL_THICKNESS = 1.0
HOLE_OFFSET = 17.5
HOLE_RADIUS = 3.325
HOLE_DEPTH = 4.5
TAB_COUNT = 6

part = s3d.cylinder("Base", BASE_RADIUS * 2, BASE_THICKNESS)
pad = s3d.at(s3d.box("Pad", TAB_OUTER_RADIUS - INNER_RADIUS, TAB_WIDTH, TAB_HEIGHT), z=BASE_THICKNESS)
pads = s3d.at(pad, on=s3d.ring(TAB_COUNT, (INNER_RADIUS + TAB_OUTER_RADIUS) / 2))
s3d.join(part, pads)
rib = s3d.at(s3d.box("Rib", WALL_THICKNESS, TAB_WIDTH, TAB_HEIGHT), z=BASE_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(TAB_COUNT, TAB_OUTER_RADIUS - WALL_THICKNESS / 2))
s3d.join(part, ribs)
s3d.hole(part, HOLE_RADIUS * 2, on=s3d.grid(2, 1, 2 * HOLE_OFFSET), depth=HOLE_DEPTH)