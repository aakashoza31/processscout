import sand3d as s3d

BOX_WIDTH = 750
BOX_HEIGHT = 500
BOX_DEPTH = 1050
TUBE_DIAMETER = 400
SHELL_THICKNESS = 2.5
TUBE_DEPTH = 1150

body = s3d.at(s3d.box("Body", BOX_WIDTH, BOX_HEIGHT, BOX_DEPTH), z=(TUBE_DEPTH - BOX_DEPTH) / 2)
tube = s3d.cylinder("OuterTube", TUBE_DIAMETER, TUBE_DEPTH)
s3d.join(body, tube)
s3d.hole(body, TUBE_DIAMETER - 2 * SHELL_THICKNESS, depth=TUBE_DEPTH)