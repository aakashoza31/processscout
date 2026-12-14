import sand3d as s3d
import math

LEG_LONG = 80.0
LEG_SHORT = 50.0
THICKNESS = 8.0
INNER_FILLET = 4.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 20.0
SECOND_BOSS_OFFSET = 5.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 10.0
HOLE_START_OFFSET = 5.0
POCKET_WIDTH = 10.0
POCKET_LENGTH = 20.0
POCKET_DEPTH = 4.0
CHAMFER_SIZE = 0.8

profile = s3d.poly([(0, 0), (THICKNESS, 0), (THICKNESS, LEG_SHORT - INNER_FILLET), s3d.arc(through=(12, 50), to=(LEG_LONG, LEG_SHORT)), (LEG_LONG, 0), (0, 0)])
body = s3d.revolve("Part", profile)
pocket_profile = s3d.rect(POCKET_LENGTH, POCKET_WIDTH, chamfer=CHAMFER_SIZE)
s3d.pocket(body, pocket_profile, depth=POCKET_DEPTH, on=s3d.Frame((LEG_LONG / 2, 0, LEG_SHORT + POCKET_DEPTH)) )