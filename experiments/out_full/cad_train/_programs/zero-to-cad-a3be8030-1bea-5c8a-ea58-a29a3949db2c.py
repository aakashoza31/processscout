import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 30.0
BASE_THICKNESS = 4.0
LEG_HEIGHT = 20.0
LEG_THICKNESS = 3.0
HINGE_RADIUS = 8.0
HINGE_THICKNESS = 0.6
HINGE_ARC_ANGLE = 120
LATCH_RADIUS = 10.0
LATCH_FILLET = 1.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
RIB_SPACING = 12.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 60.0
CHAMFER_SIZE = 0.8

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
notch = s3d.at(s3d.box("notch", BASE_LENGTH + 2.0, LEG_THICKNESS, BASE_THICKNESS + LEG_HEIGHT), y=BASE_WIDTH / 2 - LEG_THICKNESS / 2, z=-(BASE_THICKNESS + LEG_HEIGHT - BASE_THICKNESS) / 2)
base = s3d.cut(base, notch)
latch = s3d.at(s3d.cylinder("latch", 2 * LATCH_RADIUS, BASE_THICKNESS), y=BASE_WIDTH / 2 - LATCH_FILLET)
latch = s3d.fillet(latch, LATCH_FILLET, edges="all")
base = s3d.join(base, latch)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
hinge_path = s3d.arc(center=(0, 0), r=HINGE_RADIUS, start=0, end=HINGE_ARC_ANGLE)
hinge = s3d.sweep("hinge", s3d.rect(HINGE_THICKNESS, 2 * HINGE_RADIUS), hinge_path)
hinge = s3d.at(hinge, y=-BASE_WIDTH / 2 + HINGE_THICKNESS / 2, z=BASE_THICKNESS / 2)
base = s3d.join(base, hinge)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")