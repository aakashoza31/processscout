import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
SLOT_LENGTH = 50.0
SLOT_WIDTH = 10.0
BOSS_DIAMETER = 20.0
BOSS_DEPTH = 2.0
CHAMFER_DISTANCE = 0.5
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET_X = 20.0
MOUNT_HOLE_OFFSET_Y = 15.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 8.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
slot = s3d.extrude("slot_cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS + 2 * (PLATE_THICKNESS + RIB_HEIGHT), both=True)
s3d.cut(plate, slot)
s3d.pocket(plate, s3d.circle(BOSS_DIAMETER), depth=BOSS_DEPTH, on=plate.face("top"))
hole_frames = [s3d.Frame((-MOUNT_HOLE_OFFSET_X, -MOUNT_HOLE_OFFSET_Y, 0)), s3d.Frame((MOUNT_HOLE_OFFSET_X, -MOUNT_HOLE_OFFSET_Y, 0)), s3d.Frame((-MOUNT_HOLE_OFFSET_X, MOUNT_HOLE_OFFSET_Y, 0)), s3d.Frame((MOUNT_HOLE_OFFSET_X, MOUNT_HOLE_OFFSET_Y, 0))]
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=hole_frames)
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS, chamfer=CHAMFER_DISTANCE), RIB_HEIGHT)
ribs = s3d.at(rib, on=[s3d.Frame((-PLATE_LENGTH / 2 + RIB_WIDTH / 2, 0, 0)), s3d.Frame((PLATE_LENGTH / 2 - RIB_WIDTH / 2, 0, 0))], z=-RIB_HEIGHT)
s3d.join(plate, ribs)