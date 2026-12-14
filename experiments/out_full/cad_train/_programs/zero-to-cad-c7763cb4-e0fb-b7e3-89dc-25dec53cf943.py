import sand3d as s3d

OUTER_D = 30
WALL = 4
VERTICAL_H = 95
HORIZONTAL_L = 50
X_OFFSET = 17.5
RAIL_L = 25
RAIL_W = 5
RAIL_H = 4

vertical = s3d.at(s3d.cylinder("vertical pipe", OUTER_D, VERTICAL_H), x=X_OFFSET)
horizontal = s3d.at(s3d.cylinder("horizontal pipe", OUTER_D, HORIZONTAL_L), x=X_OFFSET, y=0, z=OUTER_D / 2, ry=-90)
rail = s3d.at(s3d.box("raised rail", RAIL_L, RAIL_W, RAIL_H), x=-8, y=0, z=27)
body = s3d.join(vertical, horizontal, rail)
vertical_bore = s3d.at(s3d.cylinder("vertical bore", OUTER_D - 2 * WALL, VERTICAL_H + 2), x=X_OFFSET, z=-1)
horizontal_bore = s3d.at(s3d.cylinder("horizontal bore", OUTER_D - 2 * WALL, HORIZONTAL_L + 2), x=X_OFFSET + 1, z=OUTER_D / 2, ry=-90)
s3d.cut(body, vertical_bore, horizontal_bore)
