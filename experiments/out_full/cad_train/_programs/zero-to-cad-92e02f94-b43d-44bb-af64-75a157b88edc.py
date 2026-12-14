import sand3d as s3d
OUTER_WIDTH = 80.0
OUTER_DEPTH = 50.0
HEIGHT = 20.0
WALL_THICKNESS = 5.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 20.0
POCKET_HEIGHT = 5.0
POCKET_OFFSET = 2.0
ENTRANCE_CHAMFER = 1.0
outer = s3d.poly([(-39,-25),(39,-25),(40,-24),(40,24),(39,25),(-39,25),(-40,24),(-40,-24)])
inner = s3d.poly([(-34,-20),(34,-20),(35,-19),(35,19),(34,20),(-34,20),(-35,19),(-35,-19)])
profile = s3d.cut(s3d.extrude("outer", outer, HEIGHT), s3d.extrude("cavity", inner, HEIGHT))