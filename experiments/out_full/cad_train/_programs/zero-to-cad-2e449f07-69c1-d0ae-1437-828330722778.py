import sand3d as s3d

BASE_SIDE = 80.0
LID_DIAMETER = 100.0
WALL_HEIGHT = 40.0
WALL_THICKNESS = 3.0
BASE_THICKNESS = 4.0
VENT_SPACING = 12.0
VENT_WIDTH = 6.0
VENT_HEIGHT = 3.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 15.0

inner_square_side = BASE_SIDE - 2 * WALL_THICKNESS
inner_circle_dia = LID_DIAMETER - 2 * WALL_THICKNESS
outer = s3d.loft("outer transition", s3d.at(s3d.rect(BASE_SIDE, BASE_SIDE)), s3d.at(s3d.circle(LID_DIAMETER), z=BASE_THICKNESS))
inner = s3d.loft("inner transition", s3d.at(s3d.rect(inner_square_side, inner_square_side)), s3d.at(s3d.circle(inner_circle_dia), z=BASE_THICKNESS))
shell = s3d.cut(outer, inner)
