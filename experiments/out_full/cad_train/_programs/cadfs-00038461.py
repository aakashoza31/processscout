import sand3d as s3d

X_LEFT = -2
X_RIGHT = 71
Y_FRONT = -2
Y_BACK = 26.8
FLOOR_THICKNESS = 1
RAIL_HEIGHT = 8
FRONT_RAIL_START = 0
FRONT_RAIL_END = 69
FRONT_RAIL_INNER = 24.8
BACK_RAIL_START = -2
BACK_RAIL_END = 53.2
BACK_RAIL_INNER = 0
PAD_DEPTH = 5
SMALL_PAD_DEPTH = 6

floor = s3d.box("Floor", X_RIGHT - X_LEFT, Y_BACK - Y_FRONT, FLOOR_THICKNESS)
s3d.at(floor, x=(X_LEFT + X_RIGHT) / 2, y=(Y_FRONT + Y_BACK) / 2)
back_rail = s3d.box("Back rail", FRONT_RAIL_END - FRONT_RAIL_START, Y_BACK - FRONT_RAIL_INNER, RAIL_HEIGHT)
s3d.at(back_rail, x=(FRONT_RAIL_START + FRONT_RAIL_END) / 2, y=(FRONT_RAIL_INNER + Y_BACK) / 2)
front_rail = s3d.box("Front rail", BACK_RAIL_END - BACK_RAIL_START, BACK_RAIL_INNER - Y_FRONT, RAIL_HEIGHT)
s3d.at(front_rail, x=(BACK_RAIL_START + BACK_RAIL_END) / 2, y=(Y_FRONT + BACK_RAIL_INNER) / 2)

pad1 = s3d.box("Raised pad 1", 6, 4, PAD_DEPTH - FLOOR_THICKNESS)
s3d.at(pad1, x=3, y=12.4, z=FLOOR_THICKNESS)
pad2 = s3d.box("Raised pad 2", 5, 4, PAD_DEPTH - FLOOR_THICKNESS)
s3d.at(pad2, x=14.5, y=12.4, z=FLOOR_THICKNESS)
pad3 = s3d.box("Raised pad 3", 10, 8, PAD_DEPTH - FLOOR_THICKNESS)
s3d.at(pad3, x=36.3, y=12.8, z=FLOOR_THICKNESS)
pad4 = s3d.box("Raised pad 4", 5.2, 8.4, PAD_DEPTH - FLOOR_THICKNESS)
s3d.at(pad4, x=50.6, y=16.6, z=FLOOR_THICKNESS)
small_pad = s3d.box("Small raised pad", 2, 8, SMALL_PAD_DEPTH - FLOOR_THICKNESS)
s3d.at(small_pad, x=-1, y=12.4, z=FLOOR_THICKNESS)

s3d.join(floor, back_rail, front_rail, pad1, pad2, pad3, pad4, small_pad)