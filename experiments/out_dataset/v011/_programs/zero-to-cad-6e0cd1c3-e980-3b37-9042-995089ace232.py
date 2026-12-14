import sand3d as s3d

PLATE_LEN = 80.0
PLATE_WID = 60.0
PLATE_THK = 5.0
BEARING_DIA = 20.0
RIDGE_W = 5.0
RIDGE_H = 3.0
TAB_W = 12.0
TAB_H = RIDGE_H
MOUNT_HOLE_D = 8.0
MOUNT_OFFSET_X = 25.0
MOUNT_OFFSET_Y = 20.0
CHAMFER = 0.5
RIB_H = 3.0
RIB_T = 5.0
RIB_OFF = 10.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LEN, PLATE_WID, chamfer=CHAMFER), PLATE_THK)
vertical_rib = s3d.at(s3d.extrude("vertical rib", s3d.rect(RIB_T, PLATE_LEN - 2 * RIB_OFF, chamfer=CHAMFER), RIB_H), z=-RIB_H)
horizontal_rib = s3d.at(s3d.extrude("horizontal rib", s3d.rect(PLATE_WID - 2 * RIB_OFF, RIB_T, chamfer=CHAMFER), RIB_H), z=-RIB_H)
s3d.join(plate, vertical_rib, horizontal_rib)
s3d.hole(plate, BEARING_DIA, depth=PLATE_THK + RIDGE_H)
s3d.hole(plate, MOUNT_HOLE_D, depth=PLATE_THK, on=s3d.grid(2, 2, 2 * MOUNT_OFFSET_X, 2 * MOUNT_OFFSET_Y))