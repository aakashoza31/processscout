import sand3d as s3d
import math

OUTER_DIAMETER = 60.0
HEIGHT = 70.0
WALL_THICKNESS = 5.0
CENTRAL_HOLE_DIAMETER = 10.0
CHAMFER_DISTANCE = 1.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 30.0
RIB_COUNT = 8

outer = s3d.cylinder("Damper", OUTER_DIAMETER, HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, cavity)
s3d.hole(outer, CENTRAL_HOLE_DIAMETER)
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=30)

rib_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS - RIB_WIDTH / 2
ribs = s3d.at(s3d.extrude("Ribs", s3d.rect(RIB_WIDTH, RIB_THICKNESS), RIB_THICKNESS), on=s3d.ring(RIB_COUNT, rib_radius, start=180), z=HEIGHT / 2 - RIB_THICKNESS / 2)
s3d.join(outer, ribs)