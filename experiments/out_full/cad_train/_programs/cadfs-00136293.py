import sand3d as s3d
import math

SIDE_LENGTH = 25.4
EXTRUSION_DEPTH = 6.35
TOP_FACE_OFFSET = 10.16

TAPER_ANGLE = math.degrees(math.atan(TOP_FACE_OFFSET / EXTRUSION_DEPTH))
solid = s3d.extrude("ChamferedSolid", s3d.rect(SIDE_LENGTH, SIDE_LENGTH), EXTRUSION_DEPTH, taper=TAPER_ANGLE)