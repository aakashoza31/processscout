import sand3d as s3d
import math

BASE_WIDTH = 60.0
BASE_DEPTH = 30.0
BASE_HEIGHT = 30.0
TOWER_WIDTH = 30.0
TOWER_HEIGHT = 30.0
DRAFT_ANGLE = 10.0
HOLE_DIAMETER = 13.71

base = s3d.box("Base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
tower_profile = s3d.rect(TOWER_WIDTH, BASE_DEPTH)
tower = s3d.extrude("Tapered upright", tower_profile, TOWER_HEIGHT, taper=DRAFT_ANGLE)
tower = s3d.at(tower, x=15.0, z=BASE_HEIGHT)
part = s3d.join(base, tower)
s3d.hole(part, HOLE_DIAMETER, on=s3d.Frame((15.0, 0.0, BASE_HEIGHT + TOWER_HEIGHT)))