import sand3d as s3d
RADIUS = 40.0
WALL_THICKNESS = 3.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 20.0
SLOT_OFFSET = 5.0
CHAMFER_DIST = 1.0
BASE_HEIGHT = 6.0
BASE_WIDTH = 2 * RADIUS * 0.6
BASE_THICKNESS = 4.0

dome = s3d.cylinder("SlidingKnob", 2 * RADIUS, WALL_THICKNESS)
s3d.fillet(dome, WALL_THICKNESS / 2, edges="top bottom")
base = s3d.at(s3d.box("Base", BASE_WIDTH, BASE_THICKNESS, BASE_HEIGHT), y=-RADIUS / 2)
s3d.join(dome, base)