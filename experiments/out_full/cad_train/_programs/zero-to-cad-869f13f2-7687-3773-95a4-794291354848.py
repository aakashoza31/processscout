import sand3d as s3d
import math
GEAR_OUTER_RADIUS = 30.0
GEAR_INNER_RADIUS = 15.0
GEAR_THICKNESS = 8.0
FLANGE_THICKNESS = 4.0
NUM_TEETH = 12
TOOTH_DEPTH = 5.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_RADIUS = 20.0
CHAMFER_DIST = 0.5
base = s3d.extrude("Gear", s3d.circle(2 * GEAR_OUTER_RADIUS), GEAR_THICKNESS)
tooth_width = (2 * math.pi * GEAR_OUTER_RADIUS) / NUM_TEETH * 0.6
tooth = s3d.box("Tooth", tooth_width, TOOTH_DEPTH, GEAR_THICKNESS)
teeth = s3d.at(tooth, on=s3d.ring(NUM_TEETH, GEAR_OUTER_RADIUS + TOOTH_DEPTH / 2))
s3d.join(base, teeth)
flange = s3d.at(s3d.cylinder("Inner Flange", 2 * GEAR_INNER_RADIUS, FLANGE_THICKNESS), z=GEAR_THICKNESS)
s3d.join(base, flange)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_RADIUS))
s3d.chamfer(base, CHAMFER_DIST, edges="side")