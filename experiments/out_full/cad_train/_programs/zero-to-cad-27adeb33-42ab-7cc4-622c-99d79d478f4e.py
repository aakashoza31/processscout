import sand3d as s3d

SHELF_LENGTH = 100.0
FRONT_WIDTH = 80.0
REAR_WIDTH = 40.0
SHELF_THICKNESS = 8.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 4.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_FROM_FRONT = 12.0
HOLE_SPACING = 30.0
CHAMFER_DISTANCE = 1.5
STEPS = 5
STEP_LEN = SHELF_LENGTH / STEPS

shelf = s3d.extrude("shelf", s3d.rect(FRONT_WIDTH, SHELF_THICKNESS), STEP_LEN)
bay1 = s3d.extrude("bay1", s3d.rect(FRONT_WIDTH - (FRONT_WIDTH - REAR_WIDTH) / STEPS, SHELF_THICKNESS), STEP_LEN)
s3d.join(shelf, s3d.at(bay1, z=STEP_LEN))
bay2 = s3d.extrude("bay2", s3d.rect(FRONT_WIDTH - 2 * (FRONT_WIDTH - REAR_WIDTH) / STEPS, SHELF_THICKNESS), STEP_LEN)
s3d.join(shelf, s3d.at(bay2, z=2 * STEP_LEN))
bay3 = s3d.extrude("bay3", s3d.rect(FRONT_WIDTH - 3 * (FRONT_WIDTH - REAR_WIDTH) / STEPS, SHELF_THICKNESS), STEP_LEN)
s3d.join(shelf, s3d.at(bay3, z=3 * STEP_LEN))
bay4 = s3d.extrude("bay4", s3d.rect(REAR_WIDTH, SHELF_THICKNESS), STEP_LEN)
s3d.join(shelf, s3d.at(bay4, z=4 * STEP_LEN))
s3d.chamfer(shelf, CHAMFER_DISTANCE, angle=45)

rib_overlap = CHAMFER_DISTANCE / 100
rib_bottom = SHELF_LENGTH - rib_overlap
rib = s3d.box("rib", FRONT_WIDTH * 0.6, RIB_THICKNESS, RIB_HEIGHT)
s3d.join(shelf, s3d.at(rib, z=rib_bottom))

hole_frames = [s3d.Frame((0, 0, HOLE_OFFSET_FROM_FRONT), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, 0, HOLE_OFFSET_FROM_FRONT + HOLE_SPACING), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, 0, HOLE_OFFSET_FROM_FRONT + 2 * HOLE_SPACING), normal=(1, 0, 0), up=(0, 0, 1))]
s3d.hole(shelf, HOLE_DIAMETER, on=hole_frames, depth=FRONT_WIDTH + 2 * CHAMFER_DISTANCE)