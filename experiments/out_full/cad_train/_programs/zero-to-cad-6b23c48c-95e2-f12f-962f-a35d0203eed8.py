import sand3d as s3d

WIDTH = 80.0
PLATE_THICKNESS = 5.0
BOSS_HEIGHT = 12.0
BOSS_DIAMETER = 30.0
HOLE_DIAMETER = 8.0
TEXTURE_DEPTH = 1.0
TEXTURE_PITCH = 12.0
TEXTURE_SQUARE = 4.0
EDGE_FILLET_RADIUS = 2.0
EDGE_CHAMFER = 0.5

base = s3d.extrude("BasePlate", s3d.rect(WIDTH, WIDTH, r=EDGE_FILLET_RADIUS), PLATE_THICKNESS)
s3d.chamfer(base, EDGE_CHAMFER, edges="bottom")
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER)
texture_count = int(WIDTH / TEXTURE_PITCH)
texture = s3d.at(s3d.box("TextureCutter", TEXTURE_SQUARE, TEXTURE_SQUARE, TEXTURE_DEPTH), z=PLATE_THICKNESS + BOSS_HEIGHT - TEXTURE_DEPTH)
s3d.cut(base, s3d.at(texture, on=s3d.grid(texture_count, texture_count, TEXTURE_PITCH, TEXTURE_PITCH).move(x=-WIDTH / 2 + TEXTURE_PITCH / 2, y=-WIDTH / 2 + TEXTURE_PITCH / 2)))