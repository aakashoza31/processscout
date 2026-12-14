import sand3d as s3d
OUTER_WIDTH = 25.4
OUTER_HEIGHT = 12.7
WALL = 2.54
LENGTH = 127.0
OFFSET = 25.4
body = s3d.extrude("Extruded rectangular tube", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), LENGTH)
s3d.pocket(body, s3d.rect(OUTER_WIDTH - 2 * WALL, OUTER_HEIGHT - 2 * WALL), depth=LENGTH, on=body.face("top"))
s3d.at(body, z=0)
