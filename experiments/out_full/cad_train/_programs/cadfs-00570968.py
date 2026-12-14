import sand3d as s3d
import math

WIDTH = 103.05
DEPTH = 103.05
HEIGHT = 10
CHAMFER_OFFSET = 3.42
EXTRUSION_OFFSET = 25

s3d.extrude("ChamferedExtrusion", s3d.rect(WIDTH, DEPTH), HEIGHT, taper=math.degrees(math.atan(CHAMFER_OFFSET / HEIGHT)))