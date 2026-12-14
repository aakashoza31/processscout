import sand3d as s3d
import math

GEAR_OUTER_DIA = 80.0
GEAR_PITCH_DIA = 70.0
CONE_ANGLE_DEG = 55.0
PILOT_HOLE_DIA = 6.0
FLANGE_THICKNESS = 10.0
FLANGE_DIA = 30.0
MOUNT_HOLE_DIA = 4.0
NUM_TEETH = 20
TOOTH_DEPTH = 12.0
CHAMFER_DIST = 1.0
MOUNT_INSET = 5.0

R_ROOT = GEAR_PITCH_DIA / 2
R_OUTER = GEAR_OUTER_DIA / 2
CONE_HEIGHT = (R_OUTER - R_ROOT) / math.tan(math.radians(CONE_ANGLE_DEG))
TOOTH_WIDTH = (math.pi * GEAR_PITCH_DIA / NUM_TEETH) * 0.6
TOOTH_HEIGHT = (GEAR_OUTER_DIA - GEAR_PITCH_DIA) / 2
MOUNT_RADIUS = FLANGE_DIA / 2 - MOUNT_INSET

flange = s3d.cylinder("flange", FLANGE_DIA, FLANGE_THICKNESS)
body = s3d.at(s3d.revolve("gear body", [(0, 0), (R_ROOT, 0), (R_OUTER, CONE_HEIGHT), (0, CONE_HEIGHT)]), z=FLANGE_THICKNESS)
s3d.join(flange, body)
tooth = s3d.box("tooth", TOOTH_WIDTH, TOOTH_HEIGHT, TOOTH_DEPTH)
teeth = s3d.at(tooth, z=FLANGE_THICKNESS + CONE_HEIGHT, on=s3d.ring(NUM_TEETH, R_OUTER, start=90).turn(rz=-90))
s3d.join(flange, teeth)
s3d.hole(flange, PILOT_HOLE_DIA)
s3d.hole(flange, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_RADIUS))
s3d.chamfer(flange, CHAMFER_DIST, angle=30)
