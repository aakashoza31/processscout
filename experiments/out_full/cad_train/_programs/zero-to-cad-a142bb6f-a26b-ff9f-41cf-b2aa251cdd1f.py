import sand3d as s3d
LENGTH = 80.0
WIDTH = 40.0
THICKNESS = 6.0
WALL = 2.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
RIB_SPACING = 12.0
PIN_DIAMETER = 8.0
CHAMFER_SIZE = 1.0
outer = s3d.at(s3d.extrude("outer", s3d.rect(LENGTH, WIDTH, chamfer=CHAMFER_SIZE), THICKNESS), z=1)
inner = s3d.extrude("inner", s3d.rect(LENGTH - 2 * WALL, WIDTH - 2 * WALL, chamfer=CHAMFER_SIZE), THICKNESS + 2 * WALL)
s3d.cut(outer, s3d.at(inner, z=-1))
ribs = s3d.at(s3d.extrude("ribs", s3d.rect(LENGTH - 2 * WALL, RIB_WIDTH), RIB_HEIGHT), on=[s3d.Frame((0, 0, 0)), s3d.Frame((0, -3, 0)), s3d.Frame((0, 9, 0))])
s3d.join(outer, ribs)