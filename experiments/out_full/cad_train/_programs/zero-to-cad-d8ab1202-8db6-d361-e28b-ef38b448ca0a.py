import sand3d as s3d

PULLEY_DIAMETER = 80.0
PULLEY_WIDTH = 15.0
HUB_BASE_DIAMETER = 30.0
STEP_INCREMENT = 6.0
STEP_HEIGHT = 3.0
NUM_STEPS = 3
RIM_HEIGHT = PULLEY_WIDTH - STEP_HEIGHT * NUM_STEPS
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 2.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_RADIUS = 20.0
CHAMFER_SIZE = 0.8

base_radius = HUB_BASE_DIAMETER / 2
pulley = s3d.extrude("pulley", s3d.circle(HUB_BASE_DIAMETER), STEP_HEIGHT)
step = s3d.extrude("hub step", s3d.circle(2 * (base_radius + STEP_INCREMENT / 2)), STEP_HEIGHT)
pulley = s3d.join(pulley, s3d.at(step, z=STEP_HEIGHT))
step = s3d.extrude("hub step", s3d.circle(2 * (base_radius + STEP_INCREMENT)), STEP_HEIGHT)
keyway = s3d.at(s3d.box("keyway", GROOVE_DEPTH, GROOVE_WIDTH, STEP_HEIGHT), x=HUB_BASE_DIAMETER / 2 + STEP_INCREMENT / 2 + GROOVE_DEPTH / 2)
step = s3d.cut(step, keyway)
pulley = s3d.join(pulley, s3d.at(step, z=STEP_HEIGHT * 2))
rim = s3d.extrude("rim", s3d.circle(PULLEY_DIAMETER), RIM_HEIGHT)
pulley = s3d.join(pulley, s3d.at(rim, z=STEP_HEIGHT * NUM_STEPS))
s3d.hole(pulley, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_RADIUS))
s3d.chamfer(pulley, CHAMFER_SIZE, edges="top")