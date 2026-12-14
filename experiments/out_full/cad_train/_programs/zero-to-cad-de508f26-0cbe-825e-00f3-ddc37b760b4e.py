import sand3d as s3d

OUTER_W = 100.0
OUTER_H = 70.0
FLANGE_T = 10.0
CENTER_W = 80.0
CENTER_H = 50.0
CENTER_T = 6.0
HOLE_D = 8.0
HOLE_DEPTH = 5.0
CHAMFER = 2.0
MOUNT_D = 6.0
MOUNT_OFFSET = 10.0
RIB_W = 4.0
RIB_H = 2.0

plate = s3d.extrude("plate", s3d.poly([
    (-OUTER_W / 2 + CHAMFER, -OUTER_H / 2),
    (OUTER_W / 2 - CHAMFER, -OUTER_H / 2),
    (OUTER_W / 2, -OUTER_H / 2 + CHAMFER),
    (OUTER_W / 2, OUTER_H / 2 - CHAMFER),
    (OUTER_W / 2 - CHAMFER, OUTER_H / 2),
    (-OUTER_W / 2 + CHAMFER, OUTER_H / 2),
    (-OUTER_W / 2, OUTER_H / 2 - CHAMFER),
    (-OUTER_W / 2, -OUTER_H / 2 + CHAMFER),
]), FLANGE_T)
s3d.pocket(plate, s3d.rect(CENTER_W, CENTER_H), depth=FLANGE_T - CENTER_T, on=plate.face("top"))
s3d.hole(plate, HOLE_D, depth=HOLE_DEPTH, on=(0, 0))
s3d.hole(plate, MOUNT_D, on=s3d.grid(2, 2, OUTER_W - 2 * MOUNT_OFFSET, OUTER_H - 2 * MOUNT_OFFSET))
rib = s3d.at(s3d.box("rib", RIB_W, CENTER_W, RIB_H), z=CENTER_T)
s3d.join(plate, rib)