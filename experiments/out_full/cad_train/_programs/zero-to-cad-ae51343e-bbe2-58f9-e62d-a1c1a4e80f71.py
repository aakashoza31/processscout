import sand3d as s3d

LEG_LENGTH = 50
SHEET_THICKNESS = 3
FLANGE_EXTENSION = 10
FLANGE_WIDTH = 8
CHAMFER_DIST = 1
SET_SCREW_DIAMETER = 4
SET_SCREW_DEPTH = 2
HOLE_CHAMFER = 0.2
RIB_WIDTH = 5
RIB_LENGTH = 15
RIB_HEIGHT = 2

base = s3d.extrude("Base", s3d.poly([(-29.5, -26), (20.5, -26), (20.5, -23), (30.5, -23), (30.5, 32), (20.5, 32), (20.5, 24), (-26.5, 24), (-26.5, 32), (-29.5, 32)], chamfer=CHAMFER_DIST), SHEET_THICKNESS)

def rib(name, x, y):
    return s3d.at(s3d.extrude(name, s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_HEIGHT), x=x, y=y)

s3d.join(base, rib("Rib1", -4.5, -24.5), rib("Rib2", -28, -1))
s3d.hole(base, SET_SCREW_DIAMETER, on=(-29.5 + LEG_LENGTH + FLANGE_EXTENSION / 2, -26 + LEG_LENGTH + FLANGE_WIDTH / 2), depth=SET_SCREW_DEPTH, csk=(SET_SCREW_DIAMETER + 2 * HOLE_CHAMFER, 90))