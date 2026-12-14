import sand3d as s3d
import math

BOX_LENGTH = 10
BOX_WIDTH = 10
BOX_HEIGHT = 10
HOLE_DIAMETER = 6
CSK_DIAMETER = 12
CSK_ANGLE = 90

part = s3d.box("Part", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
s3d.hole(part, HOLE_DIAMETER, on=part.face("top"), csk=(CSK_DIAMETER, CSK_ANGLE))