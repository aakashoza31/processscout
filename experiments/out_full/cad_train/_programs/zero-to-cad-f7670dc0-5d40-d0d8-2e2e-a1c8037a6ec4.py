import sand3d as s3d
import math

BASE_DIAMETER = 30.0
BASE_THICKNESS = 8.0
STEP_HEIGHT = 5.0
NUM_STEPS = 4
STEP_INCREMENT = 6.0
WALL_THICKNESS = 2.5
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 22.0
BELLOWS_GROOVE_WIDTH = 2.0
BELLOWS_GROOVE_DEPTH = 1.2
BELLOWS_GROOVE_SPACING_ANGLE = 30.0

base = s3d.cylinder("Part", BASE_DIAMETER, BASE_THICKNESS)
current_z = BASE_THICKNESS
for i in range(NUM_STEPS):
    diameter = BASE_DIAMETER + (i + 1) * STEP_INCREMENT
    step = s3d.at(s3d.cylinder("Step", diameter, STEP_HEIGHT), z=current_z)
    s3d.join(base, step)
    current_z += STEP_HEIGHT

s3d.chamfer(base, CHAMFER_SIZE, angle=5.0)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=[(-MOUNT_HOLE_SPACING / 2, 0, 0), (MOUNT_HOLE_SPACING / 2, 0, 0)])

outer_radius = BASE_DIAMETER / 2 + NUM_STEPS * (STEP_INCREMENT / 2)
groove_radius = outer_radius - WALL_THICKNESS / 2
groove_count = int(360 / BELLOWS_GROOVE_SPACING_ANGLE)
top_z = BASE_THICKNESS + NUM_STEPS * STEP_HEIGHT
groove_tool = s3d.box("Groove cutter", BELLOWS_GROOVE_WIDTH, BELLOWS_GROOVE_DEPTH, BELLOWS_GROOVE_DEPTH)
grooves = s3d.at(groove_tool, on=s3d.ring(groove_count, groove_radius), z=top_z - BELLOWS_GROOVE_DEPTH)
s3d.cut(base, grooves)