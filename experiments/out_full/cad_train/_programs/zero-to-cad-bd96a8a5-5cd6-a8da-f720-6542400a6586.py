import sand3d as s3d
import math

CAP_HEIGHT = 30.0
BASE_DIAMETER = 80.0
TOP_DIAMETER = 60.0
WALL_THICKNESS = 4.0
BOSS_WIDTH = 30.0
BOSS_HEIGHT = 20.0
BOSS_DEPTH = 6.0
CHAMFER_DISTANCE = 0.9
HOLE_DIAMETER = 5.0
HOLE_RADIUS = BASE_DIAMETER/2 - WALL_THICKNESS - 5.0
RIB_HEIGHT = CAP_HEIGHT - 2*WALL_THICKNESS - BOSS_DEPTH
RIB_WIDTH = 6.0
RIB_THICKNESS = 4.0

loft_slope = (BASE_DIAMETER/2 - TOP_DIAMETER/2) / CAP_HEIGHT
offset_radial = WALL_THICKNESS / math.sqrt(1 + loft_slope**2)
cavity_bottom_z = WALL_THICKNESS
cavity_top_z = CAP_HEIGHT - WALL_THICKNESS
cavity_bottom_radius = BASE_DIAMETER/2 - loft_slope*cavity_bottom_z - offset_radial
cavity_top_radius = BASE_DIAMETER/2 - loft_slope*cavity_top_z - offset_radial

body = s3d.cone("Cap", BASE_DIAMETER, CAP_HEIGHT, d2=TOP_DIAMETER)
cavity = s3d.at(s3d.cone("cavity", cavity_bottom_radius*2, cavity_top_z-cavity_bottom_z, d2=cavity_top_radius*2), z=cavity_bottom_z)
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(4, HOLE_RADIUS))
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), z=WALL_THICKNESS)
s3d.join(body, rib)
s3d.chamfer(body, CHAMFER_DISTANCE, angle=20)
