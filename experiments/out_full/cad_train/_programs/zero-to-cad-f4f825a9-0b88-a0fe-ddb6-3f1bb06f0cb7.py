import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 10.0
STEP_HEIGHT = 4.0
STEP_LENGTH = 50.0
STEP_WIDTH = 30.0
HOLE_DIAMETER = 6.0
COUNTERSINK_DIAMETER = 10.0
HOLE_DEPTH = 8.0
COUNTERSINK_DEPTH = 2.0
CHAMFER_SIZE = 1.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 5.0
RIB_SPACING = 15.0

rib_count = int(BASE_LENGTH / RIB_SPACING) + 1
step_y = (BASE_WIDTH - STEP_WIDTH) / 2
plate = s3d.box("Part", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
step = s3d.at(s3d.box("Step", STEP_LENGTH, STEP_WIDTH, STEP_HEIGHT), y=step_y, z=BASE_THICKNESS)
s3d.join(plate, step)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, csk=(COUNTERSINK_DIAMETER, 90), on=[s3d.Frame((STEP_LENGTH / 2 - 10, step_y, BASE_THICKNESS + STEP_HEIGHT)), s3d.Frame((STEP_LENGTH / 2 - 10 - 20, step_y, BASE_THICKNESS + STEP_HEIGHT))])
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, BASE_WIDTH, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING), z=-RIB_HEIGHT)
s3d.join(plate, ribs)