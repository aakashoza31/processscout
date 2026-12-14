import sand3d as s3d
import math

MODULE = 2.0
TEETH = 14
PRESSURE_ANGLE = 20.0
GEAR_THICKNESS = 10.0
FLANGE_DIAMETER = 50.0
FLANGE_THICKNESS = 5.0
CHAMFER_DISTANCE = 0.5
SHAFT_HOLE_DIAMETER = 8.0

ROOT_RADIUS = (MODULE * TEETH - 2 * 1.25 * MODULE) / 2
OUTER_RADIUS = (MODULE * TEETH + 2 * MODULE) / 2
HALF_TOOTH_ANGLE = math.radians(360 / TEETH) * 0.4
p0 = (ROOT_RADIUS * math.cos(-HALF_TOOTH_ANGLE), ROOT_RADIUS * math.sin(-HALF_TOOTH_ANGLE))
p1 = (OUTER_RADIUS * math.cos(-HALF_TOOTH_ANGLE), OUTER_RADIUS * math.sin(-HALF_TOOTH_ANGLE))
p2 = (OUTER_RADIUS * math.cos(HALF_TOOTH_ANGLE), OUTER_RADIUS * math.sin(HALF_TOOTH_ANGLE))
p3 = (ROOT_RADIUS * math.cos(HALF_TOOTH_ANGLE), ROOT_RADIUS * math.sin(HALF_TOOTH_ANGLE))

core = s3d.cylinder("gear core", ROOT_RADIUS * 2, GEAR_THICKNESS)
tooth = s3d.extrude("tooth", s3d.poly([p0, p1, p2, p3]), GEAR_THICKNESS)
teeth = s3d.at(tooth, on=s3d.ring(TEETH, 0))
s3d.join(core, teeth)
flange = s3d.at(s3d.cylinder("flange", FLANGE_DIAMETER, FLANGE_THICKNESS), z=GEAR_THICKNESS)
s3d.join(core, flange)
s3d.chamfer(core, CHAMFER_DISTANCE, edges="side")
s3d.hole(core, SHAFT_HOLE_DIAMETER)