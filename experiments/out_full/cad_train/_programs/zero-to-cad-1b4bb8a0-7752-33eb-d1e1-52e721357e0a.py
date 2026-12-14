import sand3d as s3d

LENGTH = 80.0
OVERALL_WIDTH = 50.0
STEP_WIDTH = 20.0
STEP_HEIGHT = 30.0
LOWER_HEIGHT = 22.0
CHAMFER_SIZE = 1.5
CHANNEL_WIDTH = 12.0
CHANNEL_DEPTH = 8.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 30.0
RIB_THICKNESS = 6.0
RIB_HEIGHT = 5.0

body = s3d.extrude("Stepped extrusion", s3d.poly([
    (-25 + CHAMFER_SIZE, -15), (-25, -15 + CHAMFER_SIZE), (-25, 15 - CHAMFER_SIZE),
    (-25 + CHAMFER_SIZE, 15), (-5 - CHAMFER_SIZE, 15), (-5, 15 - CHAMFER_SIZE),
    (-5, 7 + CHAMFER_SIZE), (-5 + CHAMFER_SIZE, 7), (25 - CHAMFER_SIZE, 7),
    (25, 7 - CHAMFER_SIZE), (25, -15 + CHAMFER_SIZE), (25 - CHAMFER_SIZE, -15)
]), LENGTH)
s3d.cut(body, s3d.at(s3d.box("Channel cutter", CHANNEL_WIDTH, CHANNEL_DEPTH, LENGTH + 2 * CHAMFER_SIZE), y=3, z=LENGTH / 2 - CHAMFER_SIZE))
s3d.hole(body, MOUNT_HOLE_DIA, depth=OVERALL_WIDTH + 2 * CHAMFER_SIZE, on=[
    s3d.Frame((0, 0, LENGTH / 2 - MOUNT_HOLE_SPACING / 2), normal=(1, 0, 0)),
    s3d.Frame((0, 0, LENGTH / 2 + MOUNT_HOLE_SPACING / 2), normal=(1, 0, 0)),
    s3d.Frame((0, -4, LENGTH / 2 - MOUNT_HOLE_SPACING / 2), normal=(1, 0, 0)),
    s3d.Frame((0, -4, LENGTH / 2 + MOUNT_HOLE_SPACING / 2), normal=(1, 0, 0))])
s3d.pocket(body, s3d.rect(RIB_THICKNESS, RIB_THICKNESS), depth=RIB_HEIGHT, on=[
    s3d.Frame((-17.5, 15, 55), normal=(0, 1, 0)),
    s3d.Frame((7.5, 15, 55), normal=(0, 1, 0))])