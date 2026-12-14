import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_HEIGHT = 10.0
CHAMFER_SIZE = 2.0
RIB_WIDTH = 5.0
RIB_DEPTH = 4.0
RIB_HEIGHT = 8.0
RIB_SPACING = 12.0
RIB_OFFSET = 5.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING_X = 40.0
MOUNT_HOLE_SPACING_Y = 30.0
MOUNT_HOLE_OFFSET = 15.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_HEIGHT)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))
rib_y_offset = BASE_WIDTH / 2 - RIB_OFFSET - RIB_DEPTH / 2
rib_x_offset = BASE_LENGTH / 2 - RIB_OFFSET - RIB_DEPTH / 2
ribs_y = s3d.at(s3d.box("edge rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), z=BASE_HEIGHT, on=s3d.grid(6, 1, RIB_SPACING).move(y=rib_y_offset))
ribs_y_other = s3d.at(s3d.box("edge rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), z=BASE_HEIGHT, on=s3d.grid(6, 1, RIB_SPACING).move(y=-rib_y_offset))
ribs_x = s3d.at(s3d.box("edge rib", RIB_DEPTH, RIB_WIDTH, RIB_HEIGHT), z=BASE_HEIGHT, on=s3d.grid(1, 6, 0, RIB_SPACING).move(x=rib_x_offset))
ribs_x_other = s3d.at(s3d.box("edge rib", RIB_DEPTH, RIB_WIDTH, RIB_HEIGHT), z=BASE_HEIGHT, on=s3d.grid(1, 6, 0, RIB_SPACING).move(x=-rib_x_offset))
s3d.join(base, ribs_y, ribs_y_other, ribs_x, ribs_x_other)