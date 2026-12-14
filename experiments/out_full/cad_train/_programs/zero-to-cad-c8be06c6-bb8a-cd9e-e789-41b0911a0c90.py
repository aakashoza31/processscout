import sand3d as s3d
import math

INNER_RADIUS = 20.0
BASE_THICKNESS = 2.0
WALL_HEIGHT = 40.0
TAPER_ANGLE = 30.0
INSERT_DIAMETER = 6.0
INSERT_DEPTH = 15.0
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIAMETER = 3.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 20.0

outer_radius_top = INNER_RADIUS + WALL_HEIGHT * math.tan(math.radians(TAPER_ANGLE))
outer_radius_base = INNER_RADIUS + BASE_THICKNESS
profile = [(outer_radius_base, 0), (INNER_RADIUS, 0), (INNER_RADIUS, WALL_HEIGHT), (outer_radius_top, WALL_HEIGHT)]
body = s3d.revolve("Fitting", profile)
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, RIB_THICKNESS), x=INNER_RADIUS + RIB_THICKNESS / 2, z=WALL_HEIGHT / 2 - RIB_THICKNESS / 2)
s3d.join(body, rib)
s3d.hole(body, INSERT_DIAMETER, depth=INSERT_DEPTH, on=s3d.Frame((INSERT_DEPTH / 2, outer_radius_top - INSERT_DEPTH / 2, WALL_HEIGHT * 0.6), normal=(0, -1, 0), up=(1, 0, 0)))
mount_r = outer_radius_base - BASE_THICKNESS / 2
s3d.hole(body, MOUNT_HOLE_DIAMETER, depth=WALL_HEIGHT, on=s3d.Frame((WALL_HEIGHT / 2, mount_r, 0), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(body, MOUNT_HOLE_DIAMETER, depth=WALL_HEIGHT, on=s3d.Frame((-WALL_HEIGHT / 2, -mount_r, 0), normal=(-1, 0, 0), up=(0, 0, 1)))
s3d.chamfer(body, CHAMFER_SIZE, angle=30)