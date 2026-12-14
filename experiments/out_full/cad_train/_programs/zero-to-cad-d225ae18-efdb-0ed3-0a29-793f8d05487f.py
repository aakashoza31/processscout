import sand3d as s3d
import math

HEIGHT = 60.0
FLANGE_WIDTH = 80.0
WEB_THICKNESS = 6.0
FLANGE_THICKNESS = 8.0
CENTRAL_HOLE_DIAMETER = 20.0
MOUNTING_HOLE_DIAMETER = 6.0
MOUNTING_HOLE_SPACING = 30.0
CHAMFER_DIST = 2.0

profile = [(0, 0), (WEB_THICKNESS / 2, 0), (WEB_THICKNESS / 2, FLANGE_THICKNESS), (FLANGE_WIDTH / 2, FLANGE_THICKNESS), (FLANGE_WIDTH / 2, HEIGHT - FLANGE_THICKNESS), (WEB_THICKNESS / 2, HEIGHT - FLANGE_THICKNESS), (WEB_THICKNESS / 2, HEIGHT), (0, HEIGHT)]
solid = s3d.revolve("Solid", profile)
solid = s3d.transform(solid, rx=90, y=HEIGHT / 2)
s3d.hole(solid, CENTRAL_HOLE_DIAMETER, on=s3d.Frame((0, 0, 0), normal=(0, 0, 1)))
s3d.hole(solid, MOUNTING_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNTING_HOLE_SPACING, on=s3d.Frame((0, 0, 0), normal=(0, 0, 1))))
s3d.chamfer(solid, CHAMFER_DIST, angle=1)
