import sand3d as s3d

TRAY_LENGTH = 80.0
TRAY_WIDTH = 60.0
TRAY_HEIGHT = 10.0
WALL_THICKNESS = 2.0
BASE_THICKNESS = 2.0
RIB_WIDTH = 4.0
RIB_SPACING = 10.0
HANDLE_HEIGHT = 6.0
HANDLE_WIDTH = 20.0
HANDLE_THICKNESS = 4.0
SPLIT_GAP = 1.0
BRIDGE_THICKNESS = 1.0
HANDLE_INTERSECT = 2.0
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIA = 3.0
MOUNT_HOLE_SPACING = 30.0

tray = s3d.at(s3d.box("Tray", TRAY_LENGTH, TRAY_WIDTH, TRAY_HEIGHT), x=-2, z=4)
cavity_height = TRAY_HEIGHT - BASE_THICKNESS + TRAY_HEIGHT
cavity = s3d.at(s3d.box("Cavity", TRAY_LENGTH - 2 * WALL_THICKNESS, TRAY_WIDTH - 2 * WALL_THICKNESS, cavity_height), x=-2, z=BASE_THICKNESS + 4)
s3d.cut(tray, cavity)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, TRAY_WIDTH - 2 * WALL_THICKNESS, BASE_THICKNESS), on=s3d.grid(7, 1, RIB_SPACING).move(x=-8, y=0), x=-2, z=BASE_THICKNESS + 3)
s3d.join(tray, ribs)
handle_center_x = TRAY_LENGTH / 2 + HANDLE_THICKNESS / 2 - HANDLE_INTERSECT
handle_z = BASE_THICKNESS + (TRAY_HEIGHT - BASE_THICKNESS) / 2 + 4
handle = s3d.at(s3d.box("Handle", HANDLE_THICKNESS, HANDLE_HEIGHT, HANDLE_WIDTH), x=handle_center_x + HANDLE_THICKNESS / 2 - 2, z=handle_z - HANDLE_WIDTH / 2)
slot_length = HANDLE_THICKNESS - BRIDGE_THICKNESS
slot_center_x = handle_center_x + HANDLE_THICKNESS / 2 - (HANDLE_THICKNESS - BRIDGE_THICKNESS) / 2
slot = s3d.at(s3d.box("Handle slot", slot_length, SPLIT_GAP, HANDLE_WIDTH + 2 * CHAMFER_SIZE), x=slot_center_x + slot_length / 2 - 2, z=handle_z - (HANDLE_WIDTH + 2 * CHAMFER_SIZE) / 2)
s3d.cut(handle, slot)
s3d.join(tray, handle)
s3d.chamfer(tray, CHAMFER_SIZE, edges="top")