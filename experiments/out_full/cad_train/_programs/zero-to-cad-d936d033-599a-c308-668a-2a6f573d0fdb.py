import sand3d as s3d

LENGTH = 80
WIDTH = 30
THICKNESS = 4
WALL_THICK = 1.2
PIN_DIA = 6
PIN_CLEARANCE = 0.5
HOLE_DIA = 4
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_OFFSET = 8
RIB_THICK = 1.0

tray = s3d.box("Tray", LENGTH, WIDTH, THICKNESS)
s3d.pocket(tray, s3d.rect(LENGTH - 2 * WALL_THICK, WIDTH - 2 * WALL_THICK), depth=THICKNESS - WALL_THICK, on=tray.face("top"))
s3d.hole(tray, HOLE_DIA, on=s3d.grid(6, 1, (LENGTH - 20) / 5))
s3d.hole(tray, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, LENGTH - 2 * MOUNT_HOLE_OFFSET, WIDTH - 2 * MOUNT_HOLE_OFFSET))
slot = s3d.box("HingeSlot", PIN_DIA + 2 * PIN_CLEARANCE, THICKNESS + 2, THICKNESS + RIB_THICK)
slot = s3d.at(slot, x=-LENGTH / 2 + 10, z=-(THICKNESS + RIB_THICK) / 2)
s3d.cut(tray, slot)
rib = s3d.box("SideRib", LENGTH - 20, RIB_THICK, THICKNESS - 2 * WALL_THICK)
rib = s3d.at(rib, y=WIDTH / 2 + RIB_THICK / 2, z=WALL_THICK)
rib_other = s3d.transform(s3d.copy(rib), mirror="y")
s3d.join(tray, rib, rib_other)