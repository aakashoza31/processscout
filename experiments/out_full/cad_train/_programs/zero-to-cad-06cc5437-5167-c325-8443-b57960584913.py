import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 8.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
EXTENSION_LENGTH = 40.0
EXTENSION_WIDTH = 20.0
BASE_FILLET_RADIUS = 1.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 25.0
POCKET_DEPTH = 3.0
POCKET_MARGIN = 4.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 6.0
RIB_SPACING = 20.0
EDGE_CHAMFER = 2.0
plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
assembly = s3d.join(plate, boss)
s3d.chamfer(assembly, EDGE_CHAMFER, edges="top", angle=45)
def arm(x, y, rz):
    frame = s3d.Frame((x, y, 0)).turn(rz=rz)
    body = s3d.fillet(s3d.box("arm", EXTENSION_WIDTH, EXTENSION_LENGTH, PLATE_THICKNESS), BASE_FILLET_RADIUS, edges="side")
    body = s3d.at(body, on=frame)
    notch = s3d.box("notch", EXTENSION_WIDTH - 2 * POCKET_MARGIN, POCKET_DEPTH, EXTENSION_LENGTH - POCKET_MARGIN)
    notch = s3d.at(notch, y=-EXTENSION_LENGTH / 2 + POCKET_DEPTH / 2, z=PLATE_THICKNESS / 2, on=frame)
    body = s3d.cut(body, notch)
    tip = s3d.cylinder("tip", EXTENSION_WIDTH, PLATE_THICKNESS)
    tip = s3d.at(tip, y=EXTENSION_LENGTH / 2, on=frame)
    return s3d.join(body, tip)
arm_center = PLATE_WIDTH / 2 + EXTENSION_LENGTH / 2
assembly = s3d.join(assembly, arm(0, arm_center, 0), arm(-arm_center, 0, 90), arm(0, -arm_center, 180), arm(arm_center, 0, 270))
s3d.hole(assembly, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, PLATE_LENGTH, RIB_HEIGHT), x=-RIB_SPACING * 2, z=PLATE_THICKNESS)
ribs = s3d.at(ribs, on=s3d.grid(5, 1, RIB_SPACING))
assembly = s3d.join(assembly, ribs)
