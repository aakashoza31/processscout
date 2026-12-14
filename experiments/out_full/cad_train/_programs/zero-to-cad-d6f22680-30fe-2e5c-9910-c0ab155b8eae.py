import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
HEIGHT = 40.0
INLET_ARC_RADIUS = 12.0
INLET_CENTER_Z = 15.0
FLANGE_THICKNESS = 6.0
FLANGE_EXTRA_RADIUS = 10.0
HOLE_DIAMETER = 4.5
HOLE_COUNT = 6
HOLE_CIRCLE_RADIUS = 25.0
CHAMFER = 1.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
flange_radius = outer_radius + FLANGE_EXTRA_RADIUS
body = s3d.tube("body", OUTER_DIAMETER, inner_radius * 2, HEIGHT)
flange = s3d.at(s3d.cylinder("flange", flange_radius * 2, FLANGE_THICKNESS), z=HEIGHT)
s3d.join(body, flange)
s3d.hole(body, HOLE_DIAMETER, depth=FLANGE_THICKNESS + CHAMFER * 2, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS).offset(0).move(z=HEIGHT))
inlet_path = s3d.arc(center=(outer_radius - INLET_ARC_RADIUS, INLET_CENTER_Z), r=INLET_ARC_RADIUS, start=-90, end=90)
inlet = s3d.sweep("inlet", s3d.rect(WALL_THICKNESS, WALL_THICKNESS), inlet_path)
s3d.cut(body, inlet)
s3d.chamfer(body, CHAMFER, angle=20)
