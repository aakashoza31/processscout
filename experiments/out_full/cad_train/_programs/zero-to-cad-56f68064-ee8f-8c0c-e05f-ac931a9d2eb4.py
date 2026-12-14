import sand3d as s3d

WIDTH = 70.0
DEPTH = 45.0
PLATE_THICK = 8.0
WALL = 4.0
SLOT_W = 22.0
SLOT_H = 14.0
FILLET_R = 2.5
MOUNT_DIA = 3.5
MOUNT_SPACING_X = 52.0
MOUNT_SPACING_Y = 30.0
RIB_W = 5.0
RIB_H = 7.0
RIB_SPACING = 12.0
CHAM = 1.0

base = s3d.box("Base", WIDTH, DEPTH, PLATE_THICK)
s3d.hole(base, MOUNT_DIA, on=s3d.grid(2, 2, MOUNT_SPACING_X, MOUNT_SPACING_Y))
profile = s3d.poly([(0, 0), (0, -SLOT_H / 2), (SLOT_W / 2 - FILLET_R, -SLOT_H / 2), (SLOT_W / 2, -SLOT_H / 2 + FILLET_R), (SLOT_W / 2, SLOT_H / 2 - FILLET_R), (SLOT_W / 2 - FILLET_R, SLOT_H / 2), (0, SLOT_H / 2)])
cavity = s3d.extrude("Cavity", profile, DEPTH - 2 * WALL, on=s3d.Frame((-WALL, WALL, -PLATE_THICK / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.cut(base, cavity)
ribs = s3d.at(s3d.box("Rib", RIB_W, RIB_H, PLATE_THICK), on=s3d.grid(4, 1, RIB_SPACING).move(x=1.5, y=RIB_H / 2))
s3d.join(base, ribs)
s3d.chamfer(base, CHAM, angle=30)