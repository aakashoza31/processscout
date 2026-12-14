import sand3d as s3d
import math

OUTER_FLAT_TO_FLAT = 30.0
NUT_HEIGHT = 15.0
WALL_THICKNESS = 2.0
CHAMFER_DISTANCE = 0.5
CENTRAL_HOLE_DIAMETER = 5.0
MOUNT_HOLE_DIAMETER = 3.0

outer_radius = OUTER_FLAT_TO_FLAT / math.sqrt(3)
inner_radius = outer_radius - WALL_THICKNESS
mount_radius = outer_radius - WALL_THICKNESS / 2
outer = s3d.extrude("ShelledHexagonalBody", s3d.polygon(6, 2 * outer_radius), NUT_HEIGHT)
s3d.chamfer(outer, CHAMFER_DISTANCE, edges="side")
cavity = s3d.extrude("OpenTopCavity", s3d.polygon(6, 2 * inner_radius), NUT_HEIGHT - WALL_THICKNESS)
cavity = s3d.chamfer(cavity, CHAMFER_DISTANCE, edges="side")
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(outer, cavity)
s3d.hole(outer, CENTRAL_HOLE_DIAMETER)
s3d.hole(outer, MOUNT_HOLE_DIAMETER, on=s3d.ring(6, mount_radius))