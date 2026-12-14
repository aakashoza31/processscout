import sand3d as s3d

LENGTH = 80.0
WIDTH = 40.0
THICKNESS = 10.0
RELIEF_WIDTH = 20.0
RELIEF_HEIGHT = 8.0
RELIEF_DEPTH = THICKNESS / 2.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
CHAMFER_DISTANCE = 0.4
RIB_WIDTH = 5.0
RIB_HEIGHT = 15.0
RIB_THICKNESS = 2.0
RIB_SPACING = 30.0

base = s3d.at(s3d.box("base", LENGTH, WIDTH, THICKNESS), y=1.0, z=7.5)
s3d.pocket(base, s3d.rect(RELIEF_WIDTH, RELIEF_HEIGHT), depth=RELIEF_DEPTH + THICKNESS / 2.0, on=s3d.Frame((0, WIDTH / 2.0 + 1.0, 7.5), normal=(0, 1, 0)))
s3d.hole(base, HOLE_DIAMETER, on=[s3d.Frame((-HOLE_SPACING / 2.0, 0, 7.5), normal=(0, 1, 0)), s3d.Frame((HOLE_SPACING / 2.0, 0, 7.5), normal=(0, 1, 0))])
rib_left = s3d.chamfer(s3d.box("rib_left", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), CHAMFER_DISTANCE, angle=30)
rib_right = s3d.chamfer(s3d.box("rib_right", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), CHAMFER_DISTANCE, angle=30)
rib_left = s3d.at(rib_left, x=-RIB_SPACING / 2.0, y=-WIDTH / 2.0, z=0.0)
rib_right = s3d.at(rib_right, x=RIB_SPACING / 2.0, y=-WIDTH / 2.0, z=0.0)
s3d.join(base, rib_left, rib_right)