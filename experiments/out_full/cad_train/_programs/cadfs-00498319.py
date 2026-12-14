import sand3d as s3d

LEFT_X = -69.19
RIGHT_X = 72.81
BOTTOM_Y = 3.96
TOP_Y = 52.0
EXTRUSION_DEPTH = 25.4
CIRCLE_RADIUS = 5.85
CIRCLE_Y = 10.25

BLOCK_WIDTH = RIGHT_X - LEFT_X
BLOCK_HEIGHT = TOP_Y - BOTTOM_Y
BLOCK_CENTER_X = (LEFT_X + RIGHT_X) / 2
BLOCK_CENTER_Y = (BOTTOM_Y + TOP_Y) / 2

solid = s3d.box("solid", BLOCK_WIDTH, BLOCK_HEIGHT, EXTRUSION_DEPTH)

def boss(center_x):
    cylinder = s3d.cylinder("boss", CIRCLE_RADIUS * 2, EXTRUSION_DEPTH)
    return s3d.at(cylinder, x=center_x - BLOCK_CENTER_X, y=CIRCLE_Y - BLOCK_CENTER_Y, z=EXTRUSION_DEPTH)

solid = s3d.join(solid, boss(-61.22), boss(-17.78), boss(25.65))