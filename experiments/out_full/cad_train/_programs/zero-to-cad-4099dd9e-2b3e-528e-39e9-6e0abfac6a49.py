import sand3d as s3d

OVERALL_WIDTH = 60.0
OVERALL_HEIGHT = 50.0
DEPTH = 15.0
FOOT_FILLET = 6.0
WALL_THICKNESS = 4.0
HOLE_DIAMETER = 12.0
RIB_HEIGHT = 20.0
RIB_WIDTH = 6.0
RIB_SPACING = 25.0
CHAMFER_SIZE = 1.5
FILLET_TOP = 2.0

body = s3d.at(s3d.box("Stirrup", OVERALL_WIDTH, DEPTH, OVERALL_HEIGHT), y=-WALL_THICKNESS / 2)
s3d.fillet(body, FOOT_FILLET, edges="bottom")
cavity = s3d.at(s3d.box("Cavity", OVERALL_WIDTH - 2 * WALL_THICKNESS, DEPTH - 2 * WALL_THICKNESS, OVERALL_HEIGHT - 2 * WALL_THICKNESS), y=-WALL_THICKNESS / 2, z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((0, -WALL_THICKNESS / 2, OVERALL_HEIGHT / 2), normal=(0, 1, 0)))
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, WALL_THICKNESS, RIB_HEIGHT), y=DEPTH / 2, z=OVERALL_HEIGHT / 2 - RIB_HEIGHT / 2)
ribs = s3d.at(rib, on=s3d.grid(2, 1, RIB_SPACING))
s3d.join(body, ribs)
s3d.chamfer(body, CHAMFER_SIZE, edges="top")
s3d.fillet(body, FILLET_TOP, edges="top")