import sand3d as s3d
import math

BASE_RADIUS = 12.0
BASE_THICKNESS = 5.0
LOFT_BOTTOM_RADIUS = 8.0
LOFT_TOP_RADIUS = 22.0
LOFT_HEIGHT = 5.0
SPHERE_RADIUS = 24.0
VENT_WIDTH = 4.0
VENT_HEIGHT = 12.0
VENT_DEPTH = 10.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 40.0
CHAMFER_DIST = 0.5
RIB_RADIUS = 1.0
RIB_HEIGHT = 24.0
RIB_COUNT = 6
RIB_OFFSET = 4.8

base = s3d.cylinder('sensor base', 2 * BASE_RADIUS, BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, edges='bottom', angle=45)
s3d.join(base, s3d.cone('taper', 2 * LOFT_TOP_RADIUS, LOFT_HEIGHT, d2=2 * LOFT_BOTTOM_RADIUS))
cap = s3d.at(s3d.sphere('spherical cap', 2 * SPHERE_RADIUS), z=-13.0)
s3d.split(cap, s3d.Frame((0, 0, 0)), keep='above')
s3d.split(cap, s3d.Frame((0, 0, 24.0)), keep='below')
s3d.join(base, cap)
vent = s3d.at(s3d.box('vent cutter', VENT_WIDTH, VENT_DEPTH, VENT_HEIGHT), y=-5.0, z=14.0)
s3d.cut(base, vent)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH)
rib = s3d.cylinder('rib', 2 * RIB_RADIUS, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, RIB_OFFSET), z=20.0)
s3d.join(base, ribs)