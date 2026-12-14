import sand3d as s3d

OVERALL_WIDTH = 60.0
OVERALL_HEIGHT = 12.0
OVERALL_DEPTH = 4.0
WALL_THICKNESS = 2.0
TAB_WIDTH = 15.0
TAB_HEIGHT = 8.0
SPRING_SLOT_WIDTH = 3.0
SPRING_SLOT_HEIGHT = 6.0
FILLET_RADIUS = 0.3
HOLE1_X = 20.0
HOLE2_X = 45.0
HOLE_DIAMETER = 3.0
CBORE_DIAMETER = 5.0
CBORE_DEPTH = 2.0

clip = s3d.extrude("Clip", s3d.poly([(-30, -6), (30, -6), (30, -2), (15, -2), (15, 6), (-30, 6)]), OVERALL_DEPTH)
recess = s3d.at(s3d.box("Inner recess", OVERALL_WIDTH - 2 * WALL_THICKNESS, OVERALL_HEIGHT - WALL_THICKNESS, OVERALL_DEPTH), x=-30, y=-6, z=WALL_THICKNESS)
s3d.cut(clip, recess)
s3d.hole(clip, HOLE_DIAMETER, on=[(HOLE1_X - 30, 0), (HOLE2_X - 30, 0)])
s3d.hole(clip, HOLE_DIAMETER, cbore=(CBORE_DIAMETER, CBORE_DEPTH), on=[(HOLE1_X - 30, 0), (HOLE2_X - 30, 0)])
s3d.fillet(clip, FILLET_RADIUS, edges="top")