import sand3d as s3d

HEX_RADIUS = 30
HEX_HEIGHT = 20
WALL_THICKNESS = 3
CENTRAL_BORE_DIA = 10
TAB_WIDTH = 8
TAB_LENGTH = 15
TAB_THICKNESS = 5
CHAMFER_SIZE = 1

outer = s3d.polygon(6, HEX_RADIUS)
inner = s3d.polygon(6, HEX_RADIUS - WALL_THICKNESS)
shell = s3d.extrude("Hexagonal shell", outer, HEX_HEIGHT)
s3d.cut(shell, s3d.extrude("inner core", inner, HEX_HEIGHT))