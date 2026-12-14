import sand3d as s3d

CHANNEL_LENGTH = 100.0
EXTERNAL_SIZE = 50.0
WALL_THICKNESS = 2.0
OUTER_FILLET_RADIUS = 1.5
TAB_WIDTH = 15.0
TAB_HEIGHT = 25.0
TAB_THICKNESS = 3.0
HOLE_DIAMETER = 3.2
INNER_MARGIN = 5.0

INNER_WIDTH = EXTERNAL_SIZE - 2 * WALL_THICKNESS
CAVITY_HEIGHT = CHANNEL_LENGTH - 2 * WALL_THICKNESS

body = s3d.box("Channel", EXTERNAL_SIZE, EXTERNAL_SIZE, CHANNEL_LENGTH)
s3d.fillet(body, OUTER_FILLET_RADIUS, edges="top bottom")
cavity = s3d.at(s3d.box("Interior cavity", INNER_WIDTH, INNER_WIDTH, CAVITY_HEIGHT), z=WALL_THICKNESS)
s3d.cut(body, cavity)
top_tab = s3d.at(s3d.box("Top tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), z=CHANNEL_LENGTH)
bottom_tab = s3d.box("Bottom tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS)
s3d.join(body, top_tab, bottom_tab)

side = s3d.Frame(origin=(-EXTERNAL_SIZE / 2, 0, CHANNEL_LENGTH / 2), normal=(-1, 0, 0), up=(0, 0, 1))
rows = s3d.grid(1, 1, on=side.move(z=-30))
