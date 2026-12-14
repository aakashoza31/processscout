import sand3d as s3d

OVERALL_DIAMETER = 30.0
HEIGHT = 15.0
WALL_THICKNESS = 1.5
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
CHAMFER_DISTANCE = 0.5

part = s3d.cylinder("HollowPart", OVERALL_DIAMETER, HEIGHT)
cavity = s3d.cylinder("InteriorCavity", OVERALL_DIAMETER - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(part, cavity)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING))
s3d.chamfer(part, CHAMFER_DISTANCE, edges="top")