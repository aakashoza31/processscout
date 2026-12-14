import sand3d as s3d
OUTER_SIDE = 40.0
WALL_THICKNESS = 0.8
TUBE_LENGTH = 120.0
HOLE_DIAMETER = 5.5
EDGE_MARGIN = 10.0
CHAMFER_SIZE = 0.5
RIB_WIDTH = 30.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
body = s3d.at(s3d.box("Tube", OUTER_SIDE, OUTER_SIDE, TUBE_LENGTH), y=-RIB_THICKNESS / 2)
cavity = s3d.at(s3d.box("Cavity", OUTER_SIDE - 2 * WALL_THICKNESS, OUTER_SIDE - 2 * WALL_THICKNESS, TUBE_LENGTH - 2 * WALL_THICKNESS), y=-RIB_THICKNESS / 2, z=WALL_THICKNESS)
body = s3d.cut(body, cavity)
body = s3d.chamfer(body, CHAMFER_SIZE, edges="top bottom")
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), y=OUTER_SIDE / 2, z=TUBE_LENGTH / 2 - RIB_HEIGHT / 2)
body = s3d.join(body, rib)
hole_frames = s3d.grid(1, 6, 0, (TUBE_LENGTH - 2 * EDGE_MARGIN) / 5, on=s3d.Frame((0, -RIB_THICKNESS / 2, EDGE_MARGIN), normal=(1, 0, 0), up=(0, 0, 1)))
body = s3d.hole(body, HOLE_DIAMETER, depth=OUTER_SIDE + 2 * WALL_THICKNESS, on=hole_frames)