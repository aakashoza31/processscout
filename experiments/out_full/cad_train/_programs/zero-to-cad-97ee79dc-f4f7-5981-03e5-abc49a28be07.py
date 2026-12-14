import sand3d as s3d

WIDTH = 80.0
DEPTH = 40.0
HEIGHT = 30.0
WALL = 2.0
FILLET_RADIUS = 3.0
CHAMFER = 1.0
RIB_COUNT = 4
RIB_WIDTH = 4.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 20.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 6.0
SLOT_OFFSET = 5.0

RIB_SPACING = (DEPTH - 2 * WALL) / (RIB_COUNT - 1)
CAVITY_WIDTH = WIDTH - 2 * WALL
CAVITY_DEPTH = DEPTH - 2 * WALL
CAVITY_HEIGHT = HEIGHT - WALL
CAVITY_BOTTOM = WALL / 2 - CAVITY_HEIGHT / 2
RIB_X = WIDTH / 2 - WALL - RIB_WIDTH / 2

housing = s3d.extrude("Housing", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), HEIGHT)
cavity_tool = s3d.extrude("Cavity tool", s3d.rect(CAVITY_WIDTH, CAVITY_DEPTH, r=FILLET_RADIUS), CAVITY_HEIGHT)
cavity_tool = s3d.at(cavity_tool, z=CAVITY_BOTTOM)
housing = s3d.cut(housing, cavity_tool)

rib_frames = s3d.grid(1, RIB_COUNT, 0, RIB_SPACING).move(x=RIB_X, y=1)
ribs = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS), RIB_HEIGHT)
ribs = s3d.at(ribs, on=rib_frames, z=WALL + RIB_HEIGHT / 2)
s3d.join(housing, ribs)