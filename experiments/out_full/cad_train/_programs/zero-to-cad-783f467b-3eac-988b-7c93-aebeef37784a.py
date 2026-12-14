import sand3d as s3d

OUTER_DIAMETER = 80.0
LENGTH = 100.0
WALL_THICKNESS = 2.0
COUNTERBORE_DIAMETER = 20.0
COUNTERBORE_DEPTH = 5.0
SCREW_HOLE_DIAMETER = 4.0
SCREW_HOLE_COUNT = 4
CHAMFER_DISTANCE = 0.5

outer = s3d.cylinder("Tube", OUTER_DIAMETER, LENGTH)
inner_length = LENGTH - 2 * WALL_THICKNESS
inner = s3d.at(s3d.cylinder("Interior", OUTER_DIAMETER - 2 * WALL_THICKNESS, inner_length), z=WALL_THICKNESS)
s3d.cut(outer, inner)
s3d.hole(outer, COUNTERBORE_DIAMETER, depth=COUNTERBORE_DEPTH, on=[outer.face("top"), outer.face("bottom")])
s3d.hole(outer, SCREW_HOLE_DIAMETER, on=s3d.ring(SCREW_HOLE_COUNT, OUTER_DIAMETER / 2 - WALL_THICKNESS / 2))
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=30)