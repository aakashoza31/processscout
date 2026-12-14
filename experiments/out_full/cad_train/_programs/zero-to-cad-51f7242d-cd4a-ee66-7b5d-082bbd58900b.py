import sand3d as s3d

BASE_WIDTH = 80.0
BASE_HEIGHT = 30.0
BASE_THICKNESS = 4.0
TAB_LENGTH = 40.0
TAB_WIDTH = 20.0
HOLE_DIAMETER = 12.0
FILLET_RADIUS = 2.0
SLOT_WIDTH = 3.0
SLOT_SPACING = 6.0
SLOT_HEIGHT = BASE_HEIGHT / 2
BEVEL_WIDTH = 0.8

part = s3d.extrude("Part", s3d.poly([(-60, -15), (20, -15), (20, 5), (60, 5), (60, 25), (20, 25), (20, 15), (-60, 15)]), BASE_THICKNESS)
s3d.hole(part, HOLE_DIAMETER, on=(-20, 0))
slots = [s3d.Frame((-44, 0, BASE_THICKNESS)), s3d.Frame((-35, 0, BASE_THICKNESS)), s3d.Frame((-26, 0, BASE_THICKNESS)), s3d.Frame((-17, 0, BASE_THICKNESS)), s3d.Frame((-8, 0, BASE_THICKNESS)), s3d.Frame((1, 0, BASE_THICKNESS))]
s3d.pocket(part, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=BASE_THICKNESS, on=slots)