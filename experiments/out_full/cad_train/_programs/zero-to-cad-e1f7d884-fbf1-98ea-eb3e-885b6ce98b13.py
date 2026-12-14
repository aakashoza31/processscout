import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET_X = 0.0
MOUNT_HOLE_OFFSET_Y = 0.0
CUTOUT_WIDTH = 15.0
CUTOUT_HEIGHT = 30.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 30.0
RIB_THICKNESS = 3.0
RIB_OFFSET_Y = 5.0
OUTER_FILLET_RADIUS = CORNER_RADIUS

rib_center_x = PLATE_LENGTH / 2 - RIB_WIDTH / 2 - 2
rib_center_y = -PLATE_WIDTH / 2 + RIB_OFFSET_Y + RIB_HEIGHT / 2

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.cut(plate, s3d.at(s3d.extrude("Cutout", s3d.rect(CUTOUT_WIDTH, CUTOUT_HEIGHT), PLATE_THICKNESS + 2), z=-1))
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_THICKNESS)
ribs = [s3d.at(s3d.copy(rib), x=sign * rib_center_x, y=rib_center_y, z=PLATE_THICKNESS) for sign in (1, -1)]
s3d.join(plate, ribs)
s3d.delete(rib)
s3d.fillet(plate, OUTER_FILLET_RADIUS, edges="side")