import sand3d as s3d

FRAME_LENGTH = 100
FRAME_WIDTH = 60
FRAME_THICKNESS = 8
WALL_THICKNESS = 8
RIB_THICKNESS = 4
RIB_SPACING = 20
HOLE_DIA = 5
HOLE_PITCH = 30
HOLE_EDGE_OFFSET = 12
CHAMFER_SIZE = 1

rib_length = FRAME_LENGTH - 2 * WALL_THICKNESS
outer = s3d.extrude("frame", s3d.rect(FRAME_LENGTH, FRAME_WIDTH), FRAME_THICKNESS)
inner = s3d.extrude("opening", s3d.rect(FRAME_LENGTH - 2 * WALL_THICKNESS, FRAME_WIDTH - 2 * WALL_THICKNESS), FRAME_THICKNESS)
s3d.cut(outer, inner)
ribs = s3d.at(s3d.extrude("rib", s3d.rect(rib_length, RIB_THICKNESS), FRAME_THICKNESS), on=[s3d.Frame((0, -RIB_SPACING / 2, 0)), s3d.Frame((0, RIB_SPACING / 2, 0))])
s3d.join(outer, ribs)
s3d.chamfer(outer, CHAMFER_SIZE, edges="side")