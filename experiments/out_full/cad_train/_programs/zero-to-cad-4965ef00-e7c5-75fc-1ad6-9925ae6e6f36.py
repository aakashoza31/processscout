import sand3d as s3d

COVER_LENGTH = 80.0
COVER_WIDTH = 60.0
COVER_THICKNESS = 12.0
CORNER_RADIUS = 5.0
WALL_THICKNESS = 2.0
CHAMFER_WIDTH = 1.0
PORT_DIAMETER = 15.0
PORT_DEPTH = COVER_THICKNESS
PORT_RECESS_DIAMETER = 25.0
PORT_RECESS_DEPTH = 6.0
FILLET_RADIUS = 0.5
MOUNT_TAB_WIDTH = 8.0
MOUNT_TAB_LENGTH = 12.0
MOUNT_HOLE_DIAMETER = 4.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
RIB_SPACING = 15.0
SLOT_WIDTH = 3.0
SLOT_LENGTH = COVER_WIDTH * 0.6

cover = s3d.extrude("Cover", s3d.rect(COVER_LENGTH, COVER_WIDTH, chamfer=CHAMFER_WIDTH), COVER_THICKNESS)
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(COVER_LENGTH - 2 * WALL_THICKNESS, COVER_WIDTH - 2 * WALL_THICKNESS, chamfer=CHAMFER_WIDTH), COVER_THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(cover, cavity)
s3d.hole(cover, PORT_DIAMETER, depth=PORT_DEPTH)
s3d.pocket(cover, s3d.circle(PORT_RECESS_DIAMETER), depth=PORT_RECESS_DEPTH + WALL_THICKNESS, on=cover.face("bottom"))
tab = s3d.box("MountTab", MOUNT_TAB_WIDTH, MOUNT_TAB_LENGTH, COVER_THICKNESS)
tab_frames = [s3d.Frame((COVER_LENGTH / 2 + MOUNT_TAB_WIDTH / 2, 0, 0)), s3d.Frame((-COVER_LENGTH / 2 - MOUNT_TAB_WIDTH / 2, 0, 0)), s3d.Frame((0, COVER_WIDTH / 2 + MOUNT_TAB_WIDTH / 2, 0)), s3d.Frame((0, -COVER_WIDTH / 2 - MOUNT_TAB_WIDTH / 2, 0))]
s3d.join(cover, s3d.at(tab, on=tab_frames))
s3d.hole(cover, MOUNT_HOLE_DIAMETER, on=tab_frames)
rib_x = s3d.box("RibX", RIB_WIDTH, COVER_WIDTH - 2 * WALL_THICKNESS, RIB_HEIGHT)
rib_y = s3d.box("RibY", COVER_LENGTH - 2 * WALL_THICKNESS, RIB_WIDTH, RIB_HEIGHT)
ribs_x = s3d.at(rib_x, on=[s3d.Frame((x, 0, 0)) for x in [-23, -8, 7, 22, 37]])
ribs_y = s3d.at(rib_y, on=[s3d.Frame((0, y, 0)) for y in [-13, 2, 17]])
s3d.join(cover, ribs_x, ribs_y)
slot = s3d.box("SideSlot", COVER_THICKNESS + 2 * WALL_THICKNESS, SLOT_WIDTH, SLOT_LENGTH)
s3d.cut(cover, s3d.at(slot, x=COVER_LENGTH / 2 + (COVER_THICKNESS + 2 * WALL_THICKNESS) / 2, z=-SLOT_LENGTH / 2), s3d.at(s3d.copy(slot), x=-COVER_LENGTH / 2 + (COVER_THICKNESS + 2 * WALL_THICKNESS) / 2, z=-SLOT_LENGTH / 2))