import sand3d as s3d

OUTER_DIA = 80.0
LENGTH = 60.0
WALL_THK = 4.0
SNAP_GROOVE_WIDTH = 8.0
SNAP_GROOVE_DEPTH = 2.0
CHAMFER_LEN = 3.0
OUTER_FILLET = 2.0
HOLE_DIA = 5.0
HOLE_SPACING = 30.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 12.0
RIB_THICK = 3.0

body = s3d.cylinder("Sleeve", OUTER_DIA, LENGTH)
cavity = s3d.at(s3d.cylinder("Cavity tool", OUTER_DIA - 2 * WALL_THK, LENGTH - 2 * WALL_THK), z=WALL_THK)
s3d.cut(body, cavity)
groove = s3d.at(s3d.cylinder("Snap groove tool", OUTER_DIA - 2 * WALL_THK - SNAP_GROOVE_WIDTH, SNAP_GROOVE_DEPTH), z=LENGTH - SNAP_GROOVE_DEPTH)
s3d.cut(body, groove)
hole_tool = s3d.at(s3d.cylinder("Mounting hole tool", HOLE_DIA, LENGTH + WALL_THK), z=-WALL_THK / 2)
s3d.cut(body, s3d.at(hole_tool, x=-HOLE_SPACING / 2), s3d.at(s3d.copy(hole_tool), x=HOLE_SPACING / 2))
rib = s3d.at(s3d.box("Reinforcing rib", RIB_WIDTH, RIB_THICK, RIB_HEIGHT), x=OUTER_DIA / 2 - WALL_THK, y=-RIB_THICK / 2, z=LENGTH / 2 - RIB_HEIGHT / 2)
s3d.join(body, rib)