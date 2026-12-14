import sand3d as s3d
OUTER_SIDE = 60.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 30.0
DUCT_LENGTH = 80.0
WALL_THICKNESS = 2.0
outline = s3d.poly([(0,0),(60,0),(60,60),(0,60),(0,45),(-20,45),(-20,15),(0,15)])
inside = s3d.poly([(2,2),(58,2),(58,58),(2,58),(2,43),(-18,43),(-18,17),(2,17)])
duct = s3d.extrude('duct', outline, DUCT_LENGTH)
s3d.cut(duct, s3d.at(s3d.extrude('cavity', inside, 76), z=2))
s3d.transform(duct, x=-20, y=-30)