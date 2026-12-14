import sand3d as s3d

BLOCK_X = 60
BLOCK_Y = 40
HEIGHT = 20
BAR_WIDTH = 3
BAR_LENGTH = 58
HOLE_D = 10

body = s3d.box("body", BLOCK_X, BLOCK_Y, HEIGHT)
bar = s3d.at(s3d.box("bar", BAR_WIDTH, BAR_LENGTH, BAR_WIDTH), y=-(BLOCK_Y + BAR_LENGTH) / 2, z=(HEIGHT - BAR_WIDTH) / 2)
far_bar = s3d.transform(s3d.copy(bar), mirror="y")
s3d.join(body, bar, far_bar)
s3d.hole(body, HOLE_D)
s3d.chamfer(body, 1, edges="top")