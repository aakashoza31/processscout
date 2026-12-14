import sand3d as s3d

WIDTH = 152.4
DEPTH = 101.6
THICKNESS = 25.4
CORNER_RADIUS = 6.35
CENTER_HOLE_RADIUS = 12.7
SIDE_HOLE_RADIUS = 3.175

plate = s3d.extrude("RoundedPlate", s3d.rect(WIDTH, DEPTH, r=CORNER_RADIUS), THICKNESS)
s3d.hole(plate, CENTER_HOLE_RADIUS * 2)
side_tool = s3d.at(s3d.cylinder("SideHoleTool", SIDE_HOLE_RADIUS * 2, WIDTH + 2), y=0, z=THICKNESS / 2, ry=90)
s3d.cut(plate, side_tool)