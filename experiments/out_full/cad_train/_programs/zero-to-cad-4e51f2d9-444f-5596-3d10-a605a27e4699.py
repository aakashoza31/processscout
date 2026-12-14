import sand3d as s3d

FLANGE_WIDTH = 80.0
FLANGE_HEIGHT = 60.0
FLANGE_THICKNESS = 6.0
PAD_DIAMETER = 30.0
PAD_HEIGHT = 5.0
HOLE_DIAMETER = 5.5
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 15.0
CHAMFER_SIZE = 3.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
SLOT_WIDTH = 10.0
SLOT_HEIGHT = 20.0

base = s3d.extrude("base", s3d.poly([(-37, -30), (37, -30), (40, -27), (40, 27), (37, 30), (-37, 30), (-40, 27), (-40, -27)]), FLANGE_THICKNESS)
slot = s3d.box("slot", SLOT_WIDTH, SLOT_HEIGHT, FLANGE_THICKNESS)
s3d.cut(base, slot)
pad = s3d.cylinder("pad", PAD_DIAMETER, PAD_HEIGHT)
s3d.join(base, pad)
s3d.hole(base, HOLE_DIAMETER, on=[(-30, -HOLE_SPACING_Y / 2), (0, -HOLE_SPACING_Y / 2), (HOLE_SPACING_X, -HOLE_SPACING_Y / 2), (-30, HOLE_SPACING_Y / 2), (0, HOLE_SPACING_Y / 2), (HOLE_SPACING_X, HOLE_SPACING_Y / 2)])
rib_frames = [s3d.Frame((FLANGE_WIDTH / 2 - RIB_THICKNESS / 2, 0, FLANGE_THICKNESS)), s3d.Frame((-FLANGE_WIDTH / 2 + RIB_THICKNESS / 2, 0, FLANGE_THICKNESS))]
ribs = s3d.at(s3d.box("side ribs", RIB_THICKNESS, FLANGE_WIDTH, RIB_HEIGHT), on=rib_frames)
end_frames = [s3d.Frame((0, FLANGE_HEIGHT / 2 - RIB_THICKNESS / 2, FLANGE_THICKNESS)), s3d.Frame((0, -FLANGE_HEIGHT / 2 + RIB_THICKNESS / 2, FLANGE_THICKNESS))]
ends = s3d.at(s3d.box("end ribs", FLANGE_HEIGHT, RIB_THICKNESS, RIB_HEIGHT), on=end_frames)
s3d.join(base, ribs, ends)