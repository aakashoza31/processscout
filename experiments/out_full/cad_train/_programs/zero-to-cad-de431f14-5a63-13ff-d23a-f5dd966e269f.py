import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 50.0
BRACKET_THICKNESS = 6.0
FLANGE_RADIUS = 30.0
FLANGE_THICKNESS = 8.0
SWEEP_ANGLE = 30.0
BLIND_HOLE_DIAMETER = 5.0
BLIND_HOLE_DEPTH = 8.0
HOLE_RADIUS_FACTOR = 0.7
GUSSET_HEIGHT = 15.0
GUSSET_THICKNESS = 4.0
GUSSET_EXTENSION = 20.0
CHAMFER_SIZE = 1.0

flange_center_x = BRACKET_LENGTH / 2 - 0.1
gusset_center_x = BRACKET_LENGTH / 2 - GUSSET_EXTENSION / 2 - 0.1
gusset_center_y = -BRACKET_WIDTH / 2 + GUSSET_THICKNESS / 2
hole_radius = FLANGE_RADIUS * HOLE_RADIUS_FACTOR

base = s3d.at(s3d.box("BasePlate", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS), z=4.5)
sector_profile = s3d.poly([(0, 0), (FLANGE_RADIUS, 0), s3d.arc(center=(0, 0), r=FLANGE_RADIUS, start=0, end=SWEEP_ANGLE), (0, 0)])
flange = s3d.at(s3d.extrude("Flange", sector_profile, FLANGE_THICKNESS), x=flange_center_x, z=7.5)
gusset = s3d.at(s3d.box("Gusset", GUSSET_EXTENSION, GUSSET_THICKNESS, GUSSET_HEIGHT), x=gusset_center_x, y=gusset_center_y)
s3d.join(base, flange, gusset)
hole_frames = s3d.ring(5, hole_radius, start=-SWEEP_ANGLE / 2, angle=SWEEP_ANGLE,
    on=s3d.Frame((flange_center_x + FLANGE_RADIUS - 2, 0, 11.5), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(base, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=hole_frames)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")