import sand3d as s3d

HANDLE_LENGTH = 80.0
HANDLE_WIDTH = 30.0
HANDLE_HEIGHT = 15.0
WALL_THICKNESS = 3.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 2.0
RIB_SPACING = 8.0
RIB_PROTRUSION = 2.0
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 20.0
POCKET_DEPTH = 4.0
POCKET_WIDTH = 10.0
POCKET_HEIGHT = 8.0

handle = s3d.box("Handle", HANDLE_WIDTH, HANDLE_HEIGHT, HANDLE_LENGTH)
s3d.shell(handle, WALL_THICKNESS)

def add_rib(z):
    rib = s3d.at(s3d.box("Rib", RIB_PROTRUSION, RIB_WIDTH, RIB_HEIGHT), x=HANDLE_WIDTH / 2, y=-HANDLE_HEIGHT / 2 + WALL_THICKNESS + RIB_WIDTH / 2, z=z)
    s3d.join(handle, rib)

add_rib(0)
add_rib(8)
add_rib(16)
add_rib(24)
add_rib(32)
add_rib(40)
add_rib(48)
add_rib(56)
add_rib(64)
add_rib(72)
s3d.hole(handle, MOUNT_HOLE_DIAMETER, on=[s3d.Frame((HANDLE_WIDTH / 2, -HANDLE_HEIGHT / 4, HANDLE_LENGTH / 2 - MOUNT_HOLE_SPACING / 2), normal=(-1, 0, 0), up=(0, 0, 1)), s3d.Frame((HANDLE_WIDTH / 2, -HANDLE_HEIGHT / 4, HANDLE_LENGTH / 2 + MOUNT_HOLE_SPACING / 2), normal=(-1, 0, 0), up=(0, 0, 1))])
s3d.fillet(handle, FILLET_RADIUS, edges="top")
s3d.pocket(handle, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=handle.face("top"))