import sand3d as s3d

LENGTH = 80.0
WIDTH = 40.0
HEIGHT = 20.0
WALL = 4.0
FILLET = 5.0
INLET_R = 6.0
OUTLET_R = 6.0
MOUNT_D = 2.0
MOUNT_EDGE = 8.0
CHAMFER = 0.5
RIB_THICK = 2.0
OVERLAP = 1.0

INNER_W = WIDTH - 2 * WALL
RIB_W = INNER_W - 2 * WALL
INNER_H = HEIGHT - 2 * WALL
MX = LENGTH / 2 - MOUNT_EDGE
MZ = HEIGHT / 2 - MOUNT_EDGE
MY = WIDTH / 2 - MOUNT_EDGE
CUTTER_EXTRA = WALL
CUTTER_LENGTH = LENGTH + 2 * CUTTER_EXTRA
HOLE_LENGTH = WIDTH + 2 * CUTTER_EXTRA
HOLE_HEIGHT = HEIGHT + 2 * CUTTER_EXTRA

X_FRAME = s3d.Frame((0, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
body = s3d.extrude("Duct", s3d.rect(WIDTH, HEIGHT, r=FILLET), LENGTH, both=True, on=X_FRAME)
rib = s3d.extrude("Rib", s3d.rect(RIB_W, RIB_THICK), LENGTH, both=True, on=X_FRAME)
rib = s3d.at(rib, y=INNER_W / 2 - RIB_W / 2 + OVERLAP)
s3d.join(body, rib)
channel = s3d.extrude("Channel", s3d.rect(INNER_W, INNER_H, r=FILLET), CUTTER_LENGTH, both=True, on=X_FRAME)
s3d.cut(body, channel)
Y_FRAME = s3d.Frame((0, 0, 0), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(body, MOUNT_D, on=s3d.grid(2, 2, 2 * MX, 2 * MZ, on=Y_FRAME))
Z_FRAME = s3d.Frame((0, 0, 0))
s3d.hole(body, MOUNT_D, on=s3d.grid(2, 2, 2 * MX, 2 * MY, on=Z_FRAME))