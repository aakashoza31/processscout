import sand3d as s3d

FRAME_WIDTH = 80.0
FRAME_HEIGHT = 60.0
FRAME_THICKNESS = 8.0
OCTAGON_DIAMETER = 40.0
CORNER_CHAMFER = 3.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 20.0
RIB_OFFSET = 25.0

frame = s3d.extrude("Frame", s3d.rect(FRAME_WIDTH, FRAME_HEIGHT, chamfer=CORNER_CHAMFER), FRAME_THICKNESS)
octagon_cutter = s3d.at(s3d.extrude("Octagon cutter", s3d.polygon(8, OCTAGON_DIAMETER), 3 * FRAME_THICKNESS), z=-FRAME_THICKNESS)
s3d.cut(frame, octagon_cutter)
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), FRAME_THICKNESS), on=s3d.grid(2, 1, 2 * RIB_OFFSET), z=FRAME_THICKNESS)
s3d.join(frame, ribs)