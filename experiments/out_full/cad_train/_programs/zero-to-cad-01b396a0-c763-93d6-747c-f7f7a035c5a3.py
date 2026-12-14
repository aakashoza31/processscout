import sand3d as s3d
LENGTH = 70.0
WIDTH = 30.0
THICKNESS = 8.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
HOLE_COUNT = 3
RIB_HEIGHT = 2.0
RIB_THICKNESS = 4.0
HINGE_CUTOUT_WIDTH = 12.0
HINGE_CUTOUT_HEIGHT = 6.0
HINGE_CUTOUT_RADIUS = 3.0
CHAMFER_DISTANCE = 0.8

plate = s3d.extrude("Plate", s3d.rect(LENGTH, WIDTH, r=FILLET_RADIUS), THICKNESS)
s3d.hole(plate, HINGE_CUTOUT_WIDTH, depth=THICKNESS + RIB_HEIGHT + 2 * FILLET_RADIUS)
ribs = s3d.at(s3d.box("Rib", LENGTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(1, 2, 0, WIDTH / 2))
s3d.at(ribs, z=THICKNESS)
s3d.join(plate, ribs)
pocket_tool = s3d.extrude("Hinge pocket", s3d.rect(HINGE_CUTOUT_HEIGHT, HINGE_CUTOUT_WIDTH, r=HINGE_CUTOUT_RADIUS), THICKNESS, both=True)
pocket_tool = s3d.at(pocket_tool, x=-LENGTH / 2 + THICKNESS / 2, z=THICKNESS / 2, ry=90)
s3d.cut(plate, pocket_tool)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING))