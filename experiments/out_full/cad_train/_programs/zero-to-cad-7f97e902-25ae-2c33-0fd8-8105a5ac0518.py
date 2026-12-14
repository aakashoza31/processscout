import sand3d as s3d
OUTER_DIAMETER = 80.0
THICKNESS = 15.0
CHAMFER_DISTANCE = 2.0
BEARING_DIAMETER = 30.0
BEARING_DEPTH = 5.0
HOLE_DIAMETER = 5.0
HOLE_PATTERN_RADIUS = 30.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 15.0
RIB_THICKNESS = 3.0
SIDE_SLOT_WIDTH = 8.0
SIDE_SLOT_DEPTH = 6.0
FILLET_RADIUS = 1.0
body = s3d.cylinder("Spacer", OUTER_DIAMETER, THICKNESS - CHAMFER_DISTANCE)
bevel = s3d.at(s3d.cone("Outer chamfer", OUTER_DIAMETER, CHAMFER_DISTANCE, d2=OUTER_DIAMETER - 2 * CHAMFER_DISTANCE), z=THICKNESS - CHAMFER_DISTANCE)
s3d.join(body, bevel)
s3d.pocket(body, s3d.circle(BEARING_DIAMETER), depth=BEARING_DEPTH, on=body.face("top"))
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_PATTERN_RADIUS))
rib = s3d.box("Reinforcing rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS)
ribs = s3d.at(rib, on=[s3d.Frame((OUTER_DIAMETER / 2 - RIB_WIDTH / 2, 0, 0)), s3d.Frame((0, OUTER_DIAMETER / 2 - RIB_WIDTH / 2, 0)), s3d.Frame((-(OUTER_DIAMETER / 2 - RIB_WIDTH / 2), 0, 0)), s3d.Frame((0, -(OUTER_DIAMETER / 2 - RIB_WIDTH / 2), 0))])
s3d.join(body, ribs)
slot = s3d.at(s3d.box("side slot", OUTER_DIAMETER / 2 + 1, SIDE_SLOT_WIDTH, SIDE_SLOT_DEPTH), x=-(OUTER_DIAMETER / 2 + 0.5) + (OUTER_DIAMETER / 2 + 1) / 2, z=THICKNESS / 2 - SIDE_SLOT_DEPTH / 2)
s3d.cut(body, slot)