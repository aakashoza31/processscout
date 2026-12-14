import sand3d as s3d

OUTER_X = 2 * 7850
OUTER_Y = 2 * 8100
WALL = 620
HEIGHT = 2900
Z_OFFSET = 25.4
DIVIDER_X0 = 610
DIVIDER_X1 = 1230

front_openings = [
    (-550, 250, 1200, 2000),
    (-4750, -3830, 0, 2200),
    (3450, 6450, 0, 2200),
]
side_openings = [
    (-500, 500, 0, 2250),
    (-6500, -5500, 1000, 2250),
    (-3500, -2500, 1000, 2250),
    (2500, 3500, 1000, 2250),
    (5500, 6500, 1000, 2250),
]

x_half = OUTER_X / 2
y_half = OUTER_Y / 2
inner_y = OUTER_Y - 2 * WALL
z_center = HEIGHT / 2
cutter_depth = WALL + 2 * WALL

solid = s3d.box("front_wall", OUTER_X, WALL, HEIGHT)
solid = s3d.at(solid, y=-y_half + WALL / 2)
back = s3d.at(s3d.box("back_wall", OUTER_X, WALL, HEIGHT), y=y_half - WALL / 2)
left = s3d.at(s3d.box("left_wall", WALL, inner_y, HEIGHT), x=-x_half + WALL / 2)
right = s3d.at(s3d.box("right_wall", WALL, inner_y, HEIGHT), x=x_half - WALL / 2)
divider = s3d.at(s3d.box("central_divider", DIVIDER_X1 - DIVIDER_X0, inner_y, HEIGHT), x=(DIVIDER_X0 + DIVIDER_X1) / 2)
s3d.join(solid, back, left, right, divider)

def opening(x, y, z, width, depth, height):
    return s3d.at(s3d.box("opening_tool", width, depth, height), x=x, y=y, z=z)

front_tools = [
    opening((-550 + 250) / 2, -y_half, (1200 + 2000) / 2, 250 - (-550), cutter_depth, 2000 - 1200),
    opening((-4750 + -3830) / 2, -y_half, (0 + 2200) / 2, -3830 - (-4750), cutter_depth, 2200 - 0),
    opening((3450 + 6450) / 2, -y_half, (0 + 2200) / 2, 6450 - 3450, cutter_depth, 2200 - 0),
]
side_tools = [
    opening(x_half, (-500 + 500) / 2, (0 + 2250) / 2, cutter_depth, 500 - (-500), 2250 - 0),
    opening(x_half, (-6500 + -5500) / 2, (1000 + 2250) / 2, cutter_depth, -5500 - (-6500), 2250 - 1000),
    opening(x_half, (-3500 + -2500) / 2, (1000 + 2250) / 2, cutter_depth, -2500 - (-3500), 2250 - 1000),
    opening(x_half, (2500 + 3500) / 2, (1000 + 2250) / 2, cutter_depth, 3500 - 2500, 2250 - 1000),
    opening(x_half, (5500 + 6500) / 2, (1000 + 2250) / 2, cutter_depth, 6500 - 5500, 2250 - 1000),
]
s3d.cut(solid, *front_tools, *side_tools)
