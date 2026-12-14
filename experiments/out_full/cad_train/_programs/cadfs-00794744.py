import sand3d as s3d

OUTER_WIDTH = 200
OUTER_DEPTH = 200
OUTER_HEIGHT = 200
FRAME_THICKNESS = 10
EXTRUDE_OFFSET = 25


def edge_bar(w, d, h, x, y, z):
    return s3d.at(s3d.box("edge bar", w, d, h), x=x, y=y, z=z)

half_width = OUTER_WIDTH / 2
half_depth = OUTER_DEPTH / 2
mid_x = half_width - FRAME_THICKNESS / 2
mid_y = half_depth - FRAME_THICKNESS / 2
low_z = FRAME_THICKNESS / 2
high_z = OUTER_HEIGHT - FRAME_THICKNESS / 2

frame = edge_bar(OUTER_WIDTH, FRAME_THICKNESS, FRAME_THICKNESS, 0, -mid_y, low_z)
s3d.join(frame,
    edge_bar(OUTER_WIDTH, FRAME_THICKNESS, FRAME_THICKNESS, 0, -mid_y, high_z),
    edge_bar(OUTER_WIDTH, FRAME_THICKNESS, FRAME_THICKNESS, 0, mid_y, low_z),
    edge_bar(OUTER_WIDTH, FRAME_THICKNESS, FRAME_THICKNESS, 0, mid_y, high_z),
    edge_bar(FRAME_THICKNESS, OUTER_DEPTH, FRAME_THICKNESS, -mid_x, 0, low_z),
    edge_bar(FRAME_THICKNESS, OUTER_DEPTH, FRAME_THICKNESS, -mid_x, 0, high_z),
    edge_bar(FRAME_THICKNESS, OUTER_DEPTH, FRAME_THICKNESS, mid_x, 0, low_z),
    edge_bar(FRAME_THICKNESS, OUTER_DEPTH, FRAME_THICKNESS, mid_x, 0, high_z),
    edge_bar(FRAME_THICKNESS, FRAME_THICKNESS, OUTER_HEIGHT, -mid_x, -mid_y, 0),
    edge_bar(FRAME_THICKNESS, FRAME_THICKNESS, OUTER_HEIGHT, -mid_x, mid_y, 0),
    edge_bar(FRAME_THICKNESS, FRAME_THICKNESS, OUTER_HEIGHT, mid_x, -mid_y, 0),
    edge_bar(FRAME_THICKNESS, FRAME_THICKNESS, OUTER_HEIGHT, mid_x, mid_y, 0))