import sand3d as s3d
import math

WIDTH = 36.7
HEIGHT = 35.05 - (-4.36)
DEPTH = 25.0
FRONT_CHAMFER_OFFSET = 15.0
SIDE_CHAMFER_OFFSET = 18.0

base = s3d.box("lower_shoulder", WIDTH, HEIGHT, DEPTH-SIDE_CHAMFER_OFFSET)
taper = s3d.extrude("front_chamfers", s3d.rect(WIDTH, HEIGHT), SIDE_CHAMFER_OFFSET, taper=math.degrees(math.atan(FRONT_CHAMFER_OFFSET/SIDE_CHAMFER_OFFSET)))
taper = s3d.at(taper, z=DEPTH-SIDE_CHAMFER_OFFSET)
block = s3d.join(base, taper)