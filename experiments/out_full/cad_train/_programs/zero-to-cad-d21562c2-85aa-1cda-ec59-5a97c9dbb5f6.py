import sand3d as s3d

DUCT_LEN = 80.0
TOP_WIDTH = 30.0
BOTTOM_WIDTH = 50.0
DUCT_HEIGHT = 25.0
WALL_THK = 3.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 12.0
HOLE_DIA = 8.0
HOLE_OFFSET_Z = DUCT_HEIGHT - WALL_THK - 5.0
CHAMFER_DIST = 1.0

duct = s3d.extrude("duct", s3d.poly([(-BOTTOM_WIDTH / 2, -DUCT_HEIGHT / 2), (BOTTOM_WIDTH / 2, -DUCT_HEIGHT / 2), (TOP_WIDTH / 2, DUCT_HEIGHT / 2), (-TOP_WIDTH / 2, DUCT_HEIGHT / 2)]), DUCT_LEN)
s3d.chamfer(duct, CHAMFER_DIST)
hole_x = BOTTOM_WIDTH / 2 - (BOTTOM_WIDTH - TOP_WIDTH) / (2 * DUCT_HEIGHT) * HOLE_OFFSET_Z
hole_y = HOLE_OFFSET_Z - DUCT_HEIGHT / 2
wall = s3d.Frame((hole_x, hole_y, DUCT_LEN / 2), normal=(1, (BOTTOM_WIDTH - TOP_WIDTH) / (2 * DUCT_HEIGHT), 0), up=(0, 0, 1))
s3d.hole(duct, HOLE_DIA, on=wall)