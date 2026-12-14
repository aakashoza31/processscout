import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 40.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 3.0
BORE_WIDTH = 20.0
BORE_HEIGHT = 15.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 10.0
RIB_COUNT = 3
CHAMFER_SIZE = 2.0

body = s3d.at(s3d.box("Hollow body", OUTER_WIDTH, OUTER_HEIGHT, OUTER_LENGTH), z=RIB_HEIGHT / 2)
cavity = s3d.at(s3d.box("Shell cavity", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS, OUTER_LENGTH - 2 * WALL_THICKNESS), z=RIB_HEIGHT / 2 + WALL_THICKNESS)
s3d.cut(body, cavity)
bore = s3d.at(s3d.box("Through bore", BORE_WIDTH, BORE_HEIGHT, OUTER_LENGTH), z=RIB_HEIGHT / 2)
s3d.cut(body, bore)

rib_spacing = BORE_HEIGHT / (RIB_COUNT + 1)
rib_length = BORE_WIDTH - 2 * RIB_THICKNESS
for i in range(RIB_COUNT):
    y_offset = -BORE_HEIGHT / 2 + (i + 1) * rib_spacing
    rib = s3d.at(s3d.box("Rib", rib_length, RIB_THICKNESS, RIB_HEIGHT), x=-BORE_WIDTH / 2 + rib_length / 2, y=y_offset)
    s3d.join(body, rib)

s3d.chamfer(body, CHAMFER_SIZE, edges="top")