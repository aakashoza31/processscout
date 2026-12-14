import sand3d as s3d
import math

OUTER_RADIUS = 40
FRAME_HEIGHT = 30
BOSS_RADIUS = 10
BOSS_HEIGHT = 10
CHAMFER_DISTANCE = 1
BLIND_HOLE_DIAMETER = 5
BLIND_HOLE_DEPTH = 8
NUM_BLIND_HOLES = 6
FLANGE_WIDTH = 18
FLANGE_HEIGHT = 15
FLANGE_THICKNESS = 5

plate = s3d.cylinder("result", 2 * OUTER_RADIUS, FRAME_HEIGHT)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top bottom", angle=30)
s3d.hole(plate, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.ring(NUM_BLIND_HOLES, OUTER_RADIUS * 0.75).move(z=FRAME_HEIGHT))
flange_x_start = OUTER_RADIUS - 1.5 * FLANGE_THICKNESS
flange_center_x = flange_x_start + FLANGE_THICKNESS / 2
flange = s3d.box("flange", FLANGE_THICKNESS, FLANGE_WIDTH, FLANGE_HEIGHT)
flange = s3d.at(flange, x=flange_center_x, z=FRAME_HEIGHT - FLANGE_HEIGHT / 2)
s3d.join(plate, flange)
