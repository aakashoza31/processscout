import sand3d as s3d

X0 = -66.65
X1 = 2933.35
Y0 = 66.65
Y1 = 3066.65
CORNER_X = 933.35
CORNER_Y = 1066.65
WALL = 50
HEIGHT = 2200
INNER_LEFT = -16.65
INNER_RIGHT = 2883.35
INNER_BOTTOM = 116.65
INNER_TOP = 3016.65
INNER_CORNER_X = 954.06
INNER_CORNER_Y = 1087.36
WINDOW_BOTTOM = 899.8
WINDOW_TOP = 1899.8
WINDOW_WIDTH = 900
FRONT_X0 = 1483.35
FRONT_X1 = 2383.35
BACK_X0 = -2516.65
BACK_X1 = -1616.65
SLANTED_X0 = -576.36
SLANTED_X1 = 423.64
SLANTED_Y0 = -50
SLANTED_Y1 = 2050
PARTITION_DEPTH = 600
PARTITION_BOTTOM = 500
PARTITION_HEIGHT = 50

outer = [(CORNER_X, Y0), (X1, Y0), (X1, Y1), (X0, Y1), (X0, CORNER_Y)]
inner = [(INNER_CORNER_X, INNER_BOTTOM), (INNER_RIGHT, INNER_BOTTOM), (INNER_RIGHT, INNER_TOP), (INNER_LEFT, INNER_TOP), (INNER_LEFT, INNER_CORNER_Y)]
body = s3d.extrude("Enclosure", s3d.poly(outer), HEIGHT)
void = s3d.extrude("Interior", s3d.poly(inner), HEIGHT + 2, on=s3d.Frame((0, 0, -1)))
s3d.cut(body, void)
window_height = WINDOW_TOP - WINDOW_BOTTOM
window_z0 = (HEIGHT - window_height) / 2
front = s3d.box("Front opening tool", WINDOW_WIDTH, WALL + 20, window_height)
front = s3d.at(front, x=(FRONT_X0 + FRONT_X1) / 2, y=Y0, z=window_z0)
back = s3d.box("Back opening tool", WINDOW_WIDTH, WALL + 20, window_height)
back = s3d.at(back, x=(BACK_X0 + BACK_X1) / 2, y=Y1, z=window_z0)
s3d.cut(body, front, back)
slanted = s3d.box("Slanted opening tool", SLANTED_X1 - SLANTED_X0, SLANTED_Y1 - SLANTED_Y0, WALL + 20)
slanted = s3d.at(slanted, x=(SLANTED_X0 + SLANTED_X1) / 2, y=(SLANTED_Y0 + SLANTED_Y1) / 2, z=0, rz=45)
s3d.cut(body, slanted)
partition = s3d.box("Interior partition", INNER_RIGHT - INNER_LEFT, PARTITION_DEPTH, PARTITION_HEIGHT)
partition = s3d.at(partition, x=(INNER_LEFT + INNER_RIGHT) / 2, y=INNER_TOP - PARTITION_DEPTH / 2, z=PARTITION_BOTTOM)
s3d.join(body, partition)
s3d.transform(body, x=-(X0 + X1) / 2, y=-(Y0 + Y1) / 2)