import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 6.0
WEB_HEIGHT = 30.0
WEB_THICKNESS = 6.0
SLOT_WIDTH = 12.0
FILLET_RADIUS = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_CLEARANCE = 5.0
MOUNT_HOLE_CBORE_DIA = 6.5
MOUNT_HOLE_CBORE_DEPTH = 2.0
RIB_LENGTH = 20.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 2.0
RIB_SPACING_X = 25.0
RIB_SPACING_Y = 20.0

base = s3d.at(s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS), z=2, y=-3)
left_web = s3d.box("Left web", (BASE_LENGTH - SLOT_WIDTH) / 2, WEB_THICKNESS, WEB_HEIGHT)
left_web = s3d.at(left_web, x=-(BASE_LENGTH + SLOT_WIDTH) / 4, y=BASE_WIDTH / 2 + WEB_THICKNESS / 2 - 3, z=5)
right_web = s3d.box("Right web", (BASE_LENGTH - SLOT_WIDTH) / 2, WEB_THICKNESS, WEB_HEIGHT)
right_web = s3d.at(right_web, x=(BASE_LENGTH + SLOT_WIDTH) / 4, y=BASE_WIDTH / 2 + WEB_THICKNESS / 2 - 3, z=5)
s3d.fillet(left_web, FILLET_RADIUS, edges="side")
s3d.fillet(right_web, FILLET_RADIUS, edges="side")
s3d.join(base, left_web, right_web)
hole_frames = s3d.grid(2, 2, BASE_LENGTH - 2 * MOUNT_HOLE_CLEARANCE, BASE_WIDTH - 2 * MOUNT_HOLE_CLEARANCE, on=base.face("bottom"))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=hole_frames, cbore=(MOUNT_HOLE_CBORE_DIA, MOUNT_HOLE_CBORE_DEPTH))
ribs = s3d.at(s3d.box("Underside rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(3, 2, RIB_SPACING_X, RIB_SPACING_Y).move(x=-2.5, y=-5), x=0, y=0, z=0)
s3d.join(base, ribs)