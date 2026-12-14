import sand3d as s3d
import math
OUTER_DIAMETER = 80
THICKNESS = 10
SHELL_THICKNESS = 1.5
CHAMFER_DISTANCE = 0.8
BEARING_SEAT_RADIUS = 15
BEARING_SEAT_DEPTH = 5
HOLE_DIAMETER = 5
HOLE_OFFSET = 30
NUM_HOLES = 6
outer = s3d.at(s3d.extrude("tray", s3d.polygon(6, OUTER_DIAMETER), THICKNESS), z=5)
s3d.chamfer(outer, CHAMFER_DISTANCE, edges="side")
inner_radius = OUTER_DIAMETER / 2 - SHELL_THICKNESS / math.cos(math.radians(30))
cavity = s3d.at(s3d.extrude("cavity", s3d.polygon(6, inner_radius * 2), THICKNESS + SHELL_THICKNESS), z=6.5)
s3d.chamfer(cavity, CHAMFER_DISTANCE, edges="side")
s3d.cut(outer, cavity)
boss = s3d.at(s3d.cylinder("bearing seat", BEARING_SEAT_RADIUS * 2, BEARING_SEAT_DEPTH), z=0.5)
s3d.join(outer, boss)
s3d.hole(outer, HOLE_DIAMETER, on=s3d.ring(NUM_HOLES, HOLE_OFFSET))