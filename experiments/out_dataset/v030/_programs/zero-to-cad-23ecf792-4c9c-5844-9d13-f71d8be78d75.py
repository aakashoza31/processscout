import sand3d as s3d

KNOB_DIAMETER = 60
BASE_THICKNESS = 10
STEP_HEIGHT = 5
STEP_DIAMETER = 45
MOUNT_HOLE_DIAMETER = 8
RIB_WIDTH = 8
RIB_THICKNESS = 3
RIB_HEIGHT = 30
CHAMFER_SIZE = 0.2

base = s3d.cylinder("Knob", KNOB_DIAMETER, BASE_THICKNESS)
step = s3d.at(s3d.cylinder("Step", STEP_DIAMETER, STEP_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, step)
rib_center_x = KNOB_DIAMETER / 2 - RIB_THICKNESS / 2 + RIB_WIDTH / 2
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=rib_center_x, z=BASE_THICKNESS / 2 - RIB_HEIGHT / 2)
s3d.join(base, rib)
s3d.hole(base, MOUNT_HOLE_DIAMETER)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")