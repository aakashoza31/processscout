import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 2.0
PIN_HOLE_DIAMETER = 6.0
OUTER_CHAMFER = 2.0
EDGE_CLEARANCE = 5.0
STAMP_WIDTH = 8.0
STAMP_HEIGHT = 5.0
STAMP_GAP = 3.0
STAMP_ROWS = 4
STAMP_COLS = 5
RIB_THICKNESS = 1.0
RIB_HEIGHT = 3.0

plate = s3d.extrude("LeafPlate", s3d.rect(LEAF_LENGTH, LEAF_WIDTH, chamfer=OUTER_CHAMFER), LEAF_THICKNESS)
plate = s3d.at(plate, z=LEAF_THICKNESS / 2)
s3d.hole(plate, PIN_HOLE_DIAMETER, on=(-LEAF_LENGTH / 2 + EDGE_CLEARANCE + PIN_HOLE_DIAMETER / 2, 0))
stamp = s3d.box("StampCutter", STAMP_WIDTH, STAMP_HEIGHT, LEAF_THICKNESS * 3)
stamp = s3d.at(stamp, z=-LEAF_THICKNESS)
cutters = s3d.at(stamp, on=[s3d.Frame((-20, -7.5, 0)), s3d.Frame((-9, -7.5, 0)), s3d.Frame((2, -7.5, 0)), s3d.Frame((13, -7.5, 0)), s3d.Frame((-20, 8.5, 0)), s3d.Frame((-9, 8.5, 0)), s3d.Frame((2, 8.5, 0)), s3d.Frame((13, 8.5, 0)), s3d.Frame((-20, 16.5, 0)), s3d.Frame((-9, 16.5, 0)), s3d.Frame((2, 16.5, 0)), s3d.Frame((13, 16.5, 0))])
s3d.cut(plate, cutters)
rib = s3d.box("ReinforcementRib", LEAF_LENGTH - 2 * EDGE_CLEARANCE, RIB_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, y=LEAF_WIDTH / 2 - EDGE_CLEARANCE - RIB_THICKNESS / 2, z=0)
s3d.join(plate, rib)