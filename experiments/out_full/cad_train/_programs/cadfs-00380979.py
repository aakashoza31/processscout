import sand3d as s3d

WIDTH = 69.342
HEIGHT = 140.462
Y_MIN = -39.54
Y_MAX = 100.92
Z_DEPTH = 6.35
WALL = 2.54
SLOT_X_LEFT = 15.23
SLOT_X_RIGHT = 23.27
SLOT_RADIUS = 0.944
SLOT_Z_CENTER = 3.81
SIDE_HOLE_Z_LOW = 2.6
SIDE_HOLE_Z_HIGH = 4.9
SIDE_HOLE_Y1_LOW = 86.88
SIDE_HOLE_Y1_HIGH = 93.46
SIDE_HOLE_Y2_LOW = 76.89
SIDE_HOLE_Y2_HIGH = 84.88

outer = s3d.box("Part", WIDTH, HEIGHT, Z_DEPTH)
cavity = s3d.at(s3d.box("Cavity", WIDTH - 2 * WALL, HEIGHT - 2 * WALL, Z_DEPTH - WALL + 0.2), z=WALL)
s3d.cut(outer, cavity)
slot_tool = s3d.extrude("Wall slot", s3d.slot(SLOT_X_RIGHT - SLOT_X_LEFT + 2 * SLOT_RADIUS, 2 * SLOT_RADIUS), WALL + 2, both=True)
slot_tool = s3d.at(slot_tool, x=(SLOT_X_LEFT + SLOT_X_RIGHT) / 2, y=HEIGHT / 2 - WALL / 2, z=SLOT_Z_CENTER, rx=90)
s3d.cut(outer, slot_tool)
side1 = s3d.extrude("Side opening", s3d.rect(SIDE_HOLE_Z_HIGH - SIDE_HOLE_Z_LOW, SIDE_HOLE_Y1_HIGH - SIDE_HOLE_Y1_LOW), WALL + 2, both=True)
side1 = s3d.at(side1, x=-WIDTH / 2 + WALL / 2, y=(SIDE_HOLE_Y1_LOW + SIDE_HOLE_Y1_HIGH) / 2 - (Y_MIN + Y_MAX) / 2, z=(SIDE_HOLE_Z_LOW + SIDE_HOLE_Z_HIGH) / 2, ry=90)
side2 = s3d.extrude("Side opening", s3d.rect(SIDE_HOLE_Z_HIGH - SIDE_HOLE_Z_LOW, SIDE_HOLE_Y2_HIGH - SIDE_HOLE_Y2_LOW), WALL + 2, both=True)
side2 = s3d.at(side2, x=-WIDTH / 2 + WALL / 2, y=(SIDE_HOLE_Y2_LOW + SIDE_HOLE_Y2_HIGH) / 2 - (Y_MIN + Y_MAX) / 2, z=(SIDE_HOLE_Z_LOW + SIDE_HOLE_Z_HIGH) / 2, ry=90)
s3d.cut(outer, side1, side2)