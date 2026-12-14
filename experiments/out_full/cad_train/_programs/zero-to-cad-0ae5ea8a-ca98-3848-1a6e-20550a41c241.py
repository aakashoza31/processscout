import sand3d as s3d
import math

BASE_WIDTH = 70
BASE_DEPTH = 30
BASE_THICKNESS = 6
SLOT_WIDTH = 8
SLOT_LENGTH = 40
HOLE_DIA = 5
RIB_WIDTH = 12
RIB_THICKNESS = 4
TAPER_HEIGHT = 20
TAPER_ANGLE = 5
CHAMFER_SIZE = 0.5

GUIDE_WIDTH = BASE_WIDTH - 10
GUIDE_DEPTH = BASE_DEPTH - 5
TAPER_OFFSET = TAPER_HEIGHT * math.tan(math.radians(TAPER_ANGLE))
base = s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
slot = s3d.extrude("slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BASE_THICKNESS)
base = s3d.cut(base, slot)
rib_offset = BASE_WIDTH / 2 - RIB_WIDTH / 2 - 5
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, BASE_THICKNESS), on=s3d.grid(2, 1, 2 * rib_offset))
base = s3d.join(base, ribs)
guide = s3d.extrude("guide", s3d.rect(GUIDE_WIDTH, GUIDE_DEPTH), TAPER_HEIGHT, taper=-TAPER_ANGLE)
guide = s3d.at(guide, z=BASE_THICKNESS)
base = s3d.join(base, guide)
base = s3d.chamfer(base, CHAMFER_SIZE, angle=45)